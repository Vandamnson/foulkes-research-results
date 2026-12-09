// Characteristic-zero Schur multiplicities in at most ten variables.
// The signed-strip Newton rule is described in Peng, section 5.4.
// Counts use unsigned 128-bit arithmetic; see bounds.py and README.txt.
#include <algorithm>
#include <array>
#include <atomic>
#include <cerrno>
#include <chrono>
#include <cstdint>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/file.h>
#include <sys/stat.h>
#include <unistd.h>
#include <zlib.h>

using U = __uint128_t;
using Shape = std::array<int,10>;
namespace fs=std::filesystem;
constexpr int rows=10, weight_limit=150, block_size=16384, modulus=1000000007;
constexpr int source_bits[]={1,1,2,6,12,19,27,37,48,60,73};
constexpr int target_bits[]={1,1,2,5,9,15,21,29,37,46,56,66,76,87,99,111};

void require(bool ok,const std::string& message) {
    if(!ok) throw std::runtime_error(message);
}

std::string decimal(U x) {
    std::string s;
    do {s.push_back(char('0'+x%10));x/=10;} while(x);
    std::reverse(s.begin(),s.end());return s;
}

int bound_bits(int d,int j){return (d==15?source_bits:target_bits)[j];}
// A horizontal strip query sums at most d+1 adjacent entries (d<=15).
// Four more bits suffice to recover that interval from two modular prefixes.
int bytes_per_entry(int d,int j) {
    int width=1;
    while(8*width<bound_bits(d,j)+4)width*=2;
    return width;
}

class Partitions {
    int p[rows+1][weight_limit+1]{},drop[rows][weight_limit+1]{};
public:
    Partitions(){
        p[0][0]=1;
        for(int n=1;n<=rows;++n)for(int w=0;w<=weight_limit;++w)
            p[n][w]=p[n-1][w]+(w<n?0:p[n][w-n]);
        for(int n=1;n<rows;++n)for(int w=0;w<=weight_limit;++w)
            drop[n][w]=p[n+1][w]-p[n][w];
    }
    int size(int n,int w)const{return p[n][w];}
    // Bottom row first, in increasing order. z is the weight left after
    // subtracting a rectangle ending at the next row. The adjacent
    // partition-count differences telescope to nine small table reads.
    int rank(const Shape& beta,int w)const{
        int z=beta[0]-beta[1]-1;
        int k=p[rows][w]-p[2][z];
        for(int n=2;n<rows;++n){
            z+=n*(beta[n-1]-beta[n]-1);
            k-=drop[n][z];
        }
        return k;
    }
    Shape unrank(int w,int k)const{
        Shape out{};int last=0;
        for(int n=rows;n>=2;--n){
            int low=last,high=w/n+1,all=p[n][w-n*last];
            while(high-low>1){
                int mid=(low+high)/2;
                if(all-p[n][w-n*mid]<=k)low=mid;else high=mid;
            }
            k-=all-p[n][w-n*low];
            out[n-1]=low+rows-n;last=low;w-=low;
        }
        out[0]=w+rows-1;return out;
    }
};

int powmod(int x,int e){
    int64_t a=x,out=1;
    for(;e;e/=2,a=a*a%modulus)if(e&1)out=out*a%modulus;
    return int(out);
}
int expected_dimension(int d,int j){
    int64_t choices=1;
    for(int k=1;k<=rows-1;++k)choices=choices*(d+k)/k;
    int64_t out=1;
    for(int k=1;k<=j;++k)out=out*((choices+k-1)%modulus)%modulus*powmod(k,modulus-2)%modulus;
    return int(out);
}
int weyl_dimension(const Shape& beta){
    static const int inverse=[]{
        int64_t denominator=1;
        for(int i=0;i<rows;++i)for(int j=i+1;j<rows;++j)denominator=denominator*(j-i)%modulus;
        return powmod(int(denominator),modulus-2);
    }();
    uint64_t out=inverse,batch=1;int count=0;
    for(int i=0;i<rows;++i)for(int j=i+1;j<rows;++j){
        batch*=beta[i]-beta[j];
        if(++count==4){out=out*batch%modulus;batch=1;count=0;}
    }
    return int(out*batch%modulus);
}

// The OS releases this advisory lock on exit or interruption.
class JobLock {
    int fd;
public:
    explicit JobLock(const fs::path& dir):fd(open((dir/"run.lock").c_str(),O_RDWR|O_CREAT,0600)){
        require(fd>=0 && flock(fd,LOCK_EX|LOCK_NB)==0,"another run owns the table directory");
    }
    ~JobLock(){close(fd);}
};

struct Ledger {
    int count=0;
    uint32_t crc=0;
    int dimension=0;
};
void write_ledger(const fs::path& path,const Ledger& l){
    auto tmp=path.string()+".tmp";
    {std::ofstream f(tmp);f<<"FH3 "<<l.count<<' '<<l.crc<<' '<<l.dimension<<'\n';
     f.close();require(bool(f),"cannot write checkpoint");}
    fs::rename(tmp,path);
}
Ledger read_ledger(const fs::path& path){
    Ledger l;std::string tag;std::ifstream f(path);
    require(bool(f>>tag>>l.count>>l.crc>>l.dimension)&&tag=="FH3","invalid checkpoint "+path.string());
    return l;
}
struct Mapping {
    const unsigned char* data=nullptr;
    size_t bytes=0;
    Mapping(const fs::path& path,size_t n):bytes(n){
        require(fs::file_size(path)==n,"unexpected file size: "+path.string());
        int fd=open(path.c_str(),O_RDONLY);
        require(fd!=-1,"cannot open "+path.string());
        void* addr=mmap(nullptr,n,PROT_READ,MAP_PRIVATE,fd,0);
        close(fd);require(addr!=MAP_FAILED,"cannot map "+path.string());
        data=static_cast<const unsigned char*>(addr);
    }
    ~Mapping(){if(data)munmap(const_cast<unsigned char*>(data),bytes);}
    Mapping(const Mapping&)=delete;
    Mapping(Mapping&& other)noexcept:data(other.data),bytes(other.bytes){other.data=nullptr;}
};
uint32_t file_crc(const unsigned char* p,size_t n){
    uint32_t crc=0;
    while(n){unsigned step=unsigned(std::min(n,size_t(1<<22)));crc=crc32(crc,p,step);p+=step;n-=step;}
    return crc;
}

template<class T> U interval(const unsigned char* p,int lo,int hi){
    const auto* v=reinterpret_cast<const T*>(p);
    return T(v[hi]-v[lo]);
}
class Input {
    Mapping map;
    int width;
public:
    Input(const fs::path& path,int n,int bytes,uint32_t crc):map(path,size_t(n+1)*bytes),width(bytes){
        require(file_crc(map.data,map.bytes)==crc,"CRC mismatch "+path.string());
    }
    U sum(int lo,int hi)const{
        switch(width){
            case 1:return interval<uint8_t>(map.data,lo,hi);
            case 2:return interval<uint16_t>(map.data,lo,hi);
            case 4:return interval<uint32_t>(map.data,lo,hi);
            case 8:return interval<uint64_t>(map.data,lo,hi);
            default:return interval<U>(map.data,lo,hi);
        }
    }
    U operator[](int pos)const{return sum(pos,pos+1);}
};

class HorizontalBatch {
    const Partitions& index;const Input& prev;Shape l,old{},cap{};
    int count,old_length,previous_weight,inner,min_second=0,base_cut=0;U* output;
    void leaf(int used) {
        int W=l[0]+l[1]-inner+base_cut+used;
        if(W<2*(old[2]-7))return;
        int min_low=999,max_high=-1,lo[81],hi[81];
        for(int m=0;m<count;++m) {
            lo[m]=std::max(min_second,W-(l[0]-m));
            hi[m]=std::min(l[1]+m,W-(l[1]+m));
            if(old_length<2)hi[m]=std::min(hi[m],0);
            if(lo[m]<=hi[m]){min_low=std::min(min_low,lo[m]);max_high=std::max(max_high,hi[m]);}
        }
        if(max_high<min_low)return;
        old[0]=W-min_low+9;old[1]=min_low+8;
        int first=index.rank(old,previous_weight)-min_low;
        for(int m=0;m<count;++m)if(lo[m]<=hi[m])output[m]+=prev.sum(first+lo[m],first+hi[m]+1);
    }
    void visit(int pos,int used){
        if(pos==1){leaf(used);return;}
        if(used>=inner-base_cut){for(int j=pos;j>=2;--j)old[j]=l[j]+9-j;leaf(used);return;}
        for(int cut=0;cut<=std::min(inner-base_cut-used,cap[pos]);++cut){
            old[pos]=l[pos]-cut+9-pos;visit(pos-1,used+cut);
        }
    }
public:
    HorizontalBatch(const Partitions& p,const Input& t,const Shape& base,int n,int j,int d,U* out)
       :index(p),prev(t),l(base),count(n),old_length(std::min(10,j-1)),previous_weight((j-1)*d),inner(d),output(out){}
    void add(){
        for(int j=0;j<10;++j)l[j]-=9-j;
        min_second=l[2];
        for(int j=2;j<10;++j){
            int next=j==9?0:l[j+1];
            cap[j]=l[j]-next;
            if(j>=old_length){
                if(next)return;
                cap[j]=0;base_cut+=l[j];l[j]=0;
            }
        }
        if(base_cut<=inner)visit(9,0);
    }
};

// Add the contribution of one stride simultaneously to consecutive second rows.
// For a fixed output tail below row 2, all bounds on the bottom eight moves agree.
// After fixing those eight moves, a predecessor is completely determined by its
// unsorted second particle z: the first is C-z. Cache the signed value at each z.
class TailBatch {
    struct Top { int a,b,capa,capb,d; bool valid; };
    const Partitions& index; const Input& prev;
    Shape base,cap{},beta{},remaining{};
    int stride, weight, number, low_total=999, high_total=-1, original_sum=0;
    Top tops[81]{}; U* output;
    void distribute(int used) {
        int lo[81],hi[81],min_z=999,max_z=-1;
        for(int m=0;m<number;++m){
            auto const& h=tops[m];
            int top_use=h.d-used;
            if(!h.valid||top_use<0||top_use>h.capa+h.capb){lo[m]=1;hi[m]=0;continue;}
            int lower_moves=std::max(0,top_use-h.capa);
            int upper_moves=std::min(h.capb,top_use);
            lo[m]=h.b-upper_moves*stride;hi[m]=h.b-lower_moves*stride;
            min_z=std::min(min_z,lo[m]);max_z=std::max(max_z,hi[m]);
        }
        if(min_z>max_z)return;
        Shape low=beta; int sign=0;
        for(int j=3;j<10;++j){
            int x=low[j],p=j;
            while(p>2&&low[p-1]<x){low[p]=low[p-1];--p;}
            low[p]=x;sign^=j-p;
        }
        const int C=original_sum+used*stride;
        int origin=-100000000;
        bool cached[90]{};U f[90];
        for(int m=0;m<number;++m){
            U sum=0;
            for(int z=lo[m];z<=hi[m];z+=stride){
                if(!cached[z]){
                    int a=C-z,b=z,sgn=sign;
                    if(a<b){std::swap(a,b);sgn^=1;}
                    int k;
                    if(b>low[2]){
                        if(origin==-100000000){low[0]=a;low[1]=b;origin=index.rank(low,weight)-b;}
                        k=origin+b;
                    }else{
                        Shape l;int i=0,p=2;
                        while(p<10&&low[p]>a)l[i++]=low[p++];
                        sgn^=p-2;l[i++]=a;
                        while(p<10&&low[p]>b)l[i++]=low[p++];
                        sgn^=p-2;l[i++]=b;
                        while(p<10)l[i++]=low[p++];
                        k=index.rank(l,weight);
                    }
                    U c=prev[k];f[z]=(sgn&1)?-c:c;cached[z]=true;
                }
                sum+=f[z];
            }
            output[m]+=sum;
        }
    }
    void visit(int j,int used){
        if(j==1){distribute(used);return;}
        if(used==high_total){
            for(int p=j;p>=2;--p)beta[p]=base[p];
            distribute(used);return;
        }
        int lo=std::max(0,low_total-used-remaining[j-1]);
        for(int k=lo;k<=std::min(cap[j],high_total-used);++k){
            beta[j]=base[j]-k*stride;visit(j-1,used+k);
        }
    }
public:
    TailBatch(const Partitions& p,const Input& t,const Shape& l,int s,int w,int n,U* out)
        :index(p),prev(t),base(l),stride(s),weight(w),number(n),output(out){}
    void add(int d,int length){
        int nn[16]{},last[16]{},fixed=0;
        for(int j=9;j>=2;--j){
            int v=base[j],r=v%stride;
            cap[j]=nn[r]?(v-last[r])/stride-1:v/stride;
            int smallest=r+stride*nn[r]++;last[r]=v;
            if(smallest<10-length){
                int k=(v-smallest)/stride;
                if(k>cap[j])return;
                d-=k;base[j]=smallest;cap[j]=0;++fixed;
            }
        }
        if(d<0)return;
        original_sum=base[0]+base[1]-stride*d;
        for(int j=2;j<10;++j)remaining[j]=remaining[j-1]+cap[j];
        for(int m=0;m<number;++m){
            int end[2]={base[0]-m,base[1]+m},bounds[2]{},top_d=d,total_fixed=fixed;
            bool valid=true;int lower=end[1],r1=lower%stride;
            for(int j=1;j>=0;--j){
                int v=end[j],r=v%stride;
                int count=nn[r],previous=last[r];
                if(j==0&&r==r1){++count;previous=lower;}
                bounds[j]=count?(v-previous)/stride-1:v/stride;
                int smallest=r+stride*count;
                if(smallest<10-length){
                    int k=(v-smallest)/stride;if(k>bounds[j])valid=false;
                    top_d-=k;end[j]=smallest;bounds[j]=0;++total_fixed;
                }
            }
            valid=valid&&top_d>=0&&total_fixed>=10-length;
            tops[m]={end[0],end[1],bounds[0],bounds[1],top_d,valid};
            if(valid){
                 low_total=std::min(low_total,std::max(0,top_d-bounds[0]-bounds[1]));
                 high_total=std::max(high_total,std::min(remaining[9],top_d));
            }
        }
        if(high_total>=low_total)visit(9,0);
    }
};

std::string tag(int d,int j){return "h"+std::to_string(j)+"-h"+std::to_string(d);}
void emit_layer(const fs::path& directory,const Partitions& index,int d,int j,int threads,
                const std::vector<Input>& inputs){
    const std::string name=tag(d,j);
    fs::path stem=directory/name,partial=stem.string()+".part",checkpoint=stem.string()+".progress",
             finished=stem.string()+".bin",receipt=stem.string()+".done";
    const int size=index.size(std::min(j,10),d*j),width=bytes_per_entry(d,j);
    if(fs::exists(receipt))return;
    if(fs::exists(finished)&&fs::exists(checkpoint))fs::rename(finished,partial);
    Ledger l;
    U prefix=0;
    if(fs::exists(checkpoint)){
        l=read_ledger(checkpoint);require(l.count>=0&&l.count<=size,"bad progress count");
        fs::resize_file(partial,size_t(l.count+1)*width);
        Mapping m(partial,size_t(l.count+1)*width);
        require(file_crc(m.data,m.bytes)==l.crc,"partial table CRC mismatch");
        std::memcpy(&prefix,m.data+size_t(l.count)*width,width);
    }else{
        std::ofstream f(partial,std::ios::binary|std::ios::trunc);
        f.write(reinterpret_cast<char*>(&prefix),width);f.close();require(bool(f),"cannot create layer");
        l.crc=crc32(0,reinterpret_cast<const unsigned char*>(&prefix),width);
        write_ledger(checkpoint,l);
    }
    std::ofstream out(partial,std::ios::binary|std::ios::app);
    require(bool(out),"cannot append to partial table");
    auto started=std::chrono::steady_clock::now(),reported=started;
    const int initial=l.count;
    std::cout<<"start "<<name<<" at "<<l.count<<" of "<<size<<std::endl;
    while(l.count<size){
        int first=l.count,num=std::min(block_size,size-first);
        std::vector<U> values(num);std::vector<int> dimensions(threads,0);
        std::atomic<int> next{0};std::atomic<bool> bad{false};
        auto worker=[&](int id){
            uint64_t dim=0;
            try{
                constexpr int chunk=256;
                for(int i=next.fetch_add(chunk);i<num&&!bad.load();i=next.fetch_add(chunk)){
                    int end=std::min(i+chunk,num);
                    for(int h=i;h<end;){
                        const int k=first+h;
                        Shape beta=index.unrank(d*j,k);
                        const int group_size=std::min(end-h,1+(beta[0]-beta[1]-1)/2);
                        U numerators[81]{};
                        if(j){
                            HorizontalBatch(index,inputs[j-1],beta,group_size,j,d,numerators).add();
                            for(int stride=2;stride<=j;++stride)
                                TailBatch(index,inputs[j-stride],beta,stride,(j-stride)*d,group_size,numerators)
                                    .add(d,std::min(rows,j-stride));
                        }else{numerators[0]=1;}
                        for(int m=0;m<group_size;++m){
                            if(index.rank(beta,d*j)!=k+m)throw std::runtime_error("rank/unrank mismatch");
                            U v=numerators[m];
                            if(j){
                                if(v%j)throw std::runtime_error("inexact Newton division");
                                v/=j;
                            }
                            if(v>>bound_bits(d,j))throw std::runtime_error("coefficient exceeded bound");
                            values[h+m]=v;
                            dim+=(uint64_t(v%modulus)*weyl_dimension(beta))%modulus;
                            --beta[0];++beta[1];
                        }
                        h+=group_size;
                    }
                }
            }catch(const std::exception& ex){std::cerr<<ex.what()<<std::endl;bad.store(true);}
            dimensions[id]=dim%modulus;
        };
        std::vector<std::thread> workers;
        for(int t=1;t<threads&&t<num;++t)workers.emplace_back(worker,t);
        worker(0);for(auto& t:workers)t.join();
        require(!bad.load(),"arithmetic check failed in "+name);
        std::vector<unsigned char> raw(size_t(num)*width);
        for(int i=0;i<num;++i){prefix+=values[i];std::memcpy(raw.data()+size_t(i)*width,&prefix,width);}
        out.write(reinterpret_cast<const char*>(raw.data()),raw.size());
        out.flush();require(bool(out),"write failed for "+name);
        l.crc=crc32(l.crc,raw.data(),unsigned(raw.size()));
        for(int x:dimensions)l.dimension=(l.dimension+x)%modulus;
        l.count+=num;
        write_ledger(checkpoint,l);
        const auto now=std::chrono::steady_clock::now();
        if(now-reported>=std::chrono::seconds(60)||l.count==size){
            double sec=std::chrono::duration<double>(now-started).count();
            std::cout<<name<<" "<<l.count<<"/"<<size<<" elapsed_s="<<sec
                     <<" shapes_per_s="<<(l.count-initial)/std::max(sec,1e-9)<<std::endl;
            reported=now;
        }
    }
    require(l.dimension==expected_dimension(d,j),"Weyl dimension check failed for "+name);
    out.close();fs::rename(partial,finished);write_ledger(receipt,l);
    std::cout<<"verified "<<name<<" coefficients="<<size<<" dimension_mod_p="<<l.dimension<<" crc32="<<l.crc<<std::endl;
}

Input load(const fs::path& dir,const Partitions& p,int d,int j){
    std::string s=(dir/tag(d,j)).string(); auto l=read_ledger(s+".done");
    int n=p.size(std::min(10,j),j*d);
    require(l.count==n && l.dimension==expected_dimension(d,j),"invalid layer receipt");
    return Input(s+".bin",n,bytes_per_entry(d,j),l.crc);
}
void run(const fs::path& dir,const Partitions& p,int d,int cap,int threads){
    std::vector<Input> in;
    for(int j=0;j<=cap;++j){emit_layer(dir,p,d,j,threads,in);in.push_back(load(dir,p,d,j));}
}
void compare(const fs::path& dir,const Partitions& p){
    auto f=load(dir,p,15,10),t=load(dir,p,10,15);
    int n=p.size(10,150);std::array<int,11> equal{},strict{},failure{};
    for(int i=0;i<n;++i){
        Shape beta=p.unrank(150,i);
        int len=10;while(len && beta[len-1]==10-len)--len;
        const auto a=f[i],b=t[i];
        if(a==b)++equal[len];else if(b>a)++strict[len];else{
            if(failure[len]++<10){std::cout<<"violation ";for(int j=0;j<len;++j)std::cout<<beta[j]-9+j<<' ';
            std::cout<<decimal(a)<<" > "<<decimal(b)<<'\n';}
        }
    }
    int failures=0;
    for(int r=1;r<=10;++r){failures+=failure[r];std::cout<<r<<" rows: equal "<<equal[r]<<" strict "<<strict[r]<<" violations "<<failure[r]<<'\n';}
    std::cout<<"TOTAL "<<n<<" violations "<<failures<<std::endl;
    require(!failures,"ordinary Foulkes inequality failed");
}
int main(int argc,char** argv){
    try{
        require(argc>=2&&argc<=5,"usage: full TABLEDIR [threads] [source|target|all|compare] [outer-limit]");
        fs::path dir=argv[1];fs::create_directories(dir);int threads=argc>2?std::stoi(argv[2]):4;
        require(threads>=1&&threads<=32,"worker count out of range");
        std::string side=argc>3?argv[3]:"all";int limit=argc>4?std::stoi(argv[4]):15;
        require(limit>=0&&limit<=15,"outer limit out of range");
        require(side=="all"||side=="source"||side=="target"||side=="compare","unrecognized mode");
        JobLock lock(dir);
        Partitions p;
        if(side=="source"||side=="all")run(dir,p,15,std::min(10,limit),threads);
        if(side=="target"||side=="all")run(dir,p,10,limit,threads);
        if(side=="compare"||(side=="all"&&limit==15))compare(dir,p);
        return 0;
    }catch(const std::exception& e){std::cerr<<"FAILED: "<<e.what()<<std::endl;return 1;}
}
