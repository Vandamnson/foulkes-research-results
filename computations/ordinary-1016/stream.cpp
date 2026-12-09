#include "engine.hpp"
#include "auditor.hpp"
#include <openssl/sha.h>
#include <iomanip>
#include <memory>
#include <sstream>

using Digest=std::array<unsigned char,SHA256_DIGEST_LENGTH>;
std::string hex_hash(const void* ptr,size_t n){
    Digest digest;SHA256(static_cast<const unsigned char*>(ptr),n,digest.data());
    std::ostringstream s;s<<std::hex<<std::setfill('0');
    for(auto b:digest)s<<std::setw(2)<<unsigned(b);
    return s.str();
}
std::string hash(const std::string& s){return hex_hash(s.data(),s.size());}

// Different workers may evaluate source and target chunks concurrently.
void calculate(const Partitions& index,int d,int j,const std::vector<Input>& inputs,
               int first,int start,int end,std::vector<U>& values){
    for(int h=start;h<end;){
        Shape beta=index.unrank(d*j,h);
        int group=std::min(end-h,1+(beta[0]-beta[1]-1)/2);
        U numerator[81]{};
        HorizontalBatch(index,inputs[j-1],beta,group,j,d,numerator).add();
        for(int stride=2;stride<=j;++stride)
            TailBatch(index,inputs[j-stride],beta,stride,(j-stride)*d,group,numerator)
                .add(d,std::min(rows,j-stride));
        for(int m=0;m<group;++m){
            if(index.rank(beta,d*j)!=h+m)throw std::runtime_error("batch ranking mismatch");
            U v=numerator[m];
            if(v%j)throw std::runtime_error("inexact Newton division");
            v/=j;if(v>>bound_bits(d,j))throw std::runtime_error("coefficient bound failed");
            values[h+m-first]=v;
            --beta[0];++beta[1];
        }
        h+=group;
    }
}

struct Block {
    std::vector<U> left,right;
    audit::Stats stats;
    std::string src_sha,dst_sha;
    int sample=-1;U sample_source=0,sample_target=0;
};

Block evaluate(const Partitions& index,const audit::Checker& checker,int b,int first,int size,int workers,
               const std::vector<Input>& left,const std::vector<Input>& right){
    Block block;block.left.resize(size);block.right.resize(size);
    constexpr int chunk=256;int chunks=(size+chunk-1)/chunk;
    std::atomic<int> cursor{0};std::atomic<bool> failed{false};
    auto work=[&]{
        try{
            for(int id=cursor.fetch_add(1);id<2*chunks&&!failed;id=cursor.fetch_add(1)){
                int side=id%2,start=(id/2)*chunk,end=std::min(size,start+chunk);
                calculate(index,side?10:b,side?b:10,side?right:left,first,first+start,first+end,
                          side?block.right:block.left);
            }
        }catch(const std::exception& e){std::cerr<<e.what()<<'\n';failed=true;}
    };
    std::vector<std::thread> pool;
    for(int i=1;i<workers;++i)pool.emplace_back(work);
    work();for(auto& thread:pool)thread.join();require(!failed,"worker calculation failed");
    int equal=0,strict=0,negative=0;
    for(int i=0;i<size;++i){
        if(block.left[i]==block.right[i])++equal;else if(block.left[i]<block.right[i])++strict;else ++negative;
    }
    block.stats=checker.block(first,block.left,block.right);
    int ae=0,as=0,av=0;
    for(auto& row:block.stats.counts){ae+=row[0]+row[1];as+=row[2]+row[3];av+=row[4];}
    require(ae==equal&&as==strict&&av==negative,"independent block comparison mismatch");
    block.src_sha=hex_hash(block.left.data(),size*sizeof(U));
    block.dst_sha=hex_hash(block.right.data(),size*sizeof(U));
    // One deterministically jittered sample in every fourth block, plus
    // both endpoints. Each can be re-evaluated with the upstream recurrence.
    unsigned id=first/block_size;
    if(!id||id%4==0||first+size==checker.count()){
        unsigned shift=id*747796405u+2891336453u;shift=((shift>>((shift>>28)+4))^shift)*277803737u;
        int local=!id?0:first+size==checker.count()?size-1:int((shift^(shift>>22))%unsigned(size));
        block.sample=first+local;block.sample_source=block.left[local];block.sample_target=block.right[local];
    }
    return block;
}

struct Journal {
    fs::path file;int count=0,degree;
    std::string chain;
    audit::Stats totals;
    explicit Journal(const fs::path& f,int b):file(f),degree(b),chain(hash("Foulkes-stream-v1-"+std::to_string(b))){
        if(!fs::exists(f))return;
        std::ifstream input(file,std::ios::binary);std::string line;uintmax_t good=0;
        while(std::getline(input,line)){
            if(input.eof()){input.close();fs::resize_file(file,good);break;}
            auto cut=line.rfind(' ');require(cut!=std::string::npos,"invalid manifest");
            std::string payload=line.substr(0,cut),signature=line.substr(cut+1);
            require(signature==hash(chain+" "+payload),"manifest integrity failure");
            std::istringstream s(payload);
            int first,n,sample;std::string hs,ht,a,bv;
            audit::Stats stats;
            s>>first>>n>>hs>>ht>>sample>>a>>bv>>stats.numerator[0]>>stats.numerator[1]
             >>stats.character[0]>>stats.character[1];
            for(int r=1;r<=10;++r)for(int k=0;k<5;++k)s>>stats.counts[r][k];
            require(bool(s)&&first==count&&first%block_size==0&&n>0&&n<=block_size,"manifest coverage mismatch");
            std::string trailing;require(!(s>>trailing),"unparsed manifest field");
            count+=n;totals.merge(stats);chain=signature;good+=line.size()+1;
        }
    }
    void commit(int first,const Block& b){
        require(first==count&&first%block_size==0,"misaligned block");
        std::ostringstream s;
        s<<first<<' '<<b.left.size()<<' '<<b.src_sha<<' '<<b.dst_sha<<' '<<b.sample<<' '
         <<decimal(b.sample_source)<<' '<<decimal(b.sample_target)<<' '
         <<b.stats.numerator[0]<<' '<<b.stats.numerator[1]<<' '
         <<b.stats.character[0]<<' '<<b.stats.character[1];
        for(int r=1;r<=10;++r)for(int k=0;k<5;++k)s<<' '<<b.stats.counts[r][k];
        std::string payload=s.str(),next=hash(chain+" "+payload);
        std::ofstream out(file,std::ios::binary|std::ios::app);out<<payload<<' '<<next<<'\n';out.close();
        require(bool(out),"manifest write failed");
        count+=int(b.left.size());totals.merge(b.stats);chain=next;
    }
};

std::vector<Input> open_previous(const Partitions& p,const fs::path& dir,int d,int j){
    std::vector<Input> out;
    for(int i=0;i<j;++i)out.push_back(load(dir,p,d,i));
    return out;
}

// In the balanced GL(j) weight space, twisting by det^6 preserves the
// action of S_j. Subtracting (6^j) consequently identifies the coefficient
// of h_j[h16] on this final rank interval with the coefficient of h_j[h10].
void check_determinant(const Partitions& p,const fs::path& old,const fs::path& manifest){
    int matched=0;
    for(int j=1;j<10;++j){
        auto new_table=load("tables",p,16,j),old_table=load(old,p,10,j);
        int n=p.size(j,10*j),offset=p.size(j,16*j)-n;
        for(int k=0;k<n;++k)if(new_table[offset+k]!=old_table[k])
            throw std::runtime_error("determinant-twist precursor mismatch");
        matched+=n;
    }
    std::cout<<"Determinant twist matched "<<matched<<" stored precursor coefficients"<<std::endl;
    auto smaller=load(old,p,10,10);
    auto source=open_previous(p,"tables",16,10);
    int n=p.size(10,100),offset=p.size(10,160)-n,observed=0;
    std::ifstream input(manifest);std::string line;
    while(std::getline(input,line)){
        std::istringstream fields(line);int first,count;std::string source_sha;
        fields>>first>>count>>source_sha;
        if(first+count<=offset)continue;
        std::vector<U> values(count);
        // Reconstruct the portion below the twist cutoff only for the
        // unique straddling block, so its complete hash is verified too.
        if(first<offset)calculate(p,16,10,source,first,first,offset,values);
        for(int k=std::max(first,offset);k<first+count;++k){
            values[k-first]=smaller[k-offset];++observed;
        }
        require(hex_hash(values.data(),count*sizeof(U))==source_sha,"determinant-twist source hash mismatch");
    }
    require(observed==n,"incomplete determinant-twist rank interval");
    std::cout<<"Determinant twist matched all "<<observed<<" final source coefficients with tenth row at least six"<<std::endl;
}
int main(int argc,char** argv){
    try{
        require(argc>=6&&argc<=7,"usage: stream B OLD_TABLES NEW_DIRECTORY WORKERS replay|audit-replay|recheck|lookup|determinant|run [argument]");
        int b=std::stoi(argv[1]),workers=std::stoi(argv[4]);
        fs::path old=argv[2],dir=argv[3];std::string mode=argv[5];
        int limit=mode=="run"&&argc==7?std::stoi(argv[6]):INT_MAX;
        require((b==15||b==16)&&workers>=1&&workers<=16&&limit>0,"invalid parameters");
        std::unique_ptr<JobLock> lock;
        if(mode!="lookup"&&mode!="determinant"){fs::create_directories(dir);lock=std::make_unique<JobLock>(dir);}
        Partitions index;audit::Checker checker(10*b,"controls"+std::to_string(b)+".txt");
        int size=index.size(10,10*b);
        require(size==checker.count(),"degree count mismatch");
        if(mode=="determinant"){
            require(b==16&&fs::exists(dir/"result.txt"),"complete the streamed case first");
            check_determinant(index,old,dir/"blocks.txt");return 0;
        }
        if(mode=="audit-replay"){
            require(b==15,"audit replay needs the saved case");
            auto a=load(old,index,15,10),c=load(old,index,10,15);
            audit::Stats totals;
            for(int first=0;first<size;first+=block_size){
                int n=std::min(block_size,size-first);std::vector<U> left(n),right(n);
                for(int i=0;i<n;++i){left[i]=a[first+i];right[i]=c[first+i];}
                totals.merge(checker.block(first,left,right));
            }
            checker.finish(totals,b,std::cout);return 0;
        }
        auto l=open_previous(index,b==15?old:fs::path("tables"),b,10);
        auto r=open_previous(index,old,10,b);
        if(mode=="lookup"){
            require(argc==7,"supply a comma-separated partition");
            std::string digits=argv[6];
            require(!digits.empty()&&digits.front()!=','&&digits.back()!=','&&
                    digits.find(",,")==std::string::npos&&digits.find_first_not_of("0123456789,")==std::string::npos,
                    "invalid partition syntax");
            std::replace(digits.begin(),digits.end(),',',' ');
            std::istringstream input(digits);Shape shape{};int n=0,total=0,k;
            while(input>>k){
                require(n<10&&k>0&&k<=10*b&&(n==0||shape[n-1]>=k),"invalid partition");
                shape[n++]=k;total+=k;
            }
            require(total==10*b,"wrong partition degree");
            for(int i=0;i<10;++i)shape[i]+=9-i;
            int rank=index.rank(shape,10*b);std::vector<U> a(1),c(1);
            calculate(index,b,10,l,rank,rank,rank+1,a);
            calculate(index,10,b,r,rank,rank,rank+1,c);
            std::cout<<"rank "<<rank<<" source "<<decimal(a[0])<<" target "<<decimal(c[0])<<std::endl;
            return 0;
        }
        if(mode=="recheck"){
            require(b==16,"manifest replay needs the streamed case");
            Journal journal(dir/"blocks.txt",b);
            require(journal.count==size,"complete the streamed run before replaying its hashes");
            std::ifstream file(dir/"blocks.txt");std::string line;int verified=0,id=0;
            int blocks=(size+block_size-1)/block_size;
            while(std::getline(file,line)){
                int i=id++;
                if(argc==7){if(i!=std::stoi(argv[6]))continue;}
                else if(i!=0&&i+1!=blocks&&i%701!=347)continue;
                int first,n;std::string source_sha,target_sha;
                std::istringstream fields(line);fields>>first>>n>>source_sha>>target_sha;
                auto block=evaluate(index,checker,b,first,n,workers,l,r);
                require(block.src_sha==source_sha&&block.dst_sha==target_sha,"recomputed block differs");
                verified+=n;
            }
            require(verified>0,"block index out of range");
            std::cout<<"Reproduced both block hashes for "<<verified<<" pairs"<<std::endl;
            return 0;
        }
        if(mode=="replay"){
            require(b==15,"use case 15 for an exact saved-table replay");
            auto a=load(old,index,15,10),c=load(old,index,10,15);
            std::array<int,13> fractions{0,1,2,3,7,13,21,34,46,57,73,88,100};
            for(int f:fractions){
                int first=(int(int64_t(size-1)*f/100)/block_size)*block_size;
                auto data=evaluate(index,checker,b,first,std::min(block_size,size-first),workers,l,r);
                for(int i=0;i<int(data.left.size());++i)
                    require(data.left[i]==a[first+i]&&data.right[i]==c[first+i],"stored value disagrees in replay");
                std::cout<<"replayed "<<first<<" entries "<<data.left.size()<<std::endl;
            }
            return 0;
        }
        require(mode=="run"&&b==16,"invalid streaming mode");
        Journal journal(dir/"blocks.txt",b);
        require(journal.count<=size,"manifest extends past final rank");
        auto start=std::chrono::steady_clock::now(),last=start;int initial=journal.count,blocks=0;
        std::cout<<"starting at "<<initial<<" of "<<size<<std::endl;
        while(journal.count<size&&blocks<limit){
            int first=journal.count,n=std::min(block_size,size-first);
            auto data=evaluate(index,checker,b,first,n,workers,l,r);
            journal.commit(first,data);++blocks;
            auto now=std::chrono::steady_clock::now();
            if(now-last>=std::chrono::seconds(60)||journal.count==size){
                double sec=std::chrono::duration<double>(now-start).count();
                std::cout<<journal.count<<'/'<<size<<" elapsed_s="<<sec<<" shapes_per_s="
                         <<(journal.count-initial)/sec<<std::endl;last=now;
            }
        }
        if(journal.count==size){
            std::ostringstream out;checker.finish(journal.totals,b,out);
            out<<"manifest root "<<journal.chain<<'\n';
            auto tmp=dir/"result.tmp";{std::ofstream f(tmp);f<<out.str();f.close();require(bool(f),"result write failed");}
            fs::rename(tmp,dir/"result.txt");std::cout<<out.str()<<std::flush;
        }
    }catch(const std::exception& e){std::cerr<<"FAILED "<<e.what()<<std::endl;return 1;}
}
