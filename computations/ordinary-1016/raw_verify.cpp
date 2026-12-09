// Compare exact coefficients against the original, unoptimized signed-strip
// recurrence from Peng. Compile with a pinned upstream plethysm.hpp on -I.
#define FOULKES_ROWS 10
#define FOULKES_MOD107
#ifndef RAW_HEADER
#define RAW_HEADER "plethysm.hpp"
#endif
#include RAW_HEADER
#include <filesystem>
#include <fstream>
#include <random>
#include <sstream>
#include <string>
#include <fcntl.h>
#include <sys/mman.h>
#include <unistd.h>

namespace fs=std::filesystem;
using Unsigned=__uint128_t;
class PrefixView {
    const unsigned char* values;
    size_t bytes;
    int width;
public:
    PrefixView(const fs::path& data,int n,int known_width=0):bytes(fs::file_size(data)),width(known_width?known_width:int(bytes/(n+1))){
        if((known_width?bytes<size_t(n+1)*width:bytes!=size_t(n+1)*width) || (width!=1&&width!=2&&width!=4&&width!=8&&width!=16)) std::abort();
        int fd=open(data.c_str(),O_RDONLY);if(fd<0)std::abort();
        values=static_cast<const unsigned char*>(mmap(nullptr,bytes,PROT_READ,MAP_PRIVATE,fd,0));close(fd);
        if(values==MAP_FAILED)std::abort();
    }
    PrefixView(PrefixView&& other)noexcept:values(other.values),bytes(other.bytes),width(other.width){other.values=nullptr;}
    ~PrefixView(){if(values)munmap(const_cast<unsigned char*>(values),bytes);}
    Count operator[](int rank)const{
        const unsigned char* ptr=values+size_t(rank)*width;
        Unsigned left=0,right=0;
        for(int i=width-1;i>=0;--i){left=(left<<8)+ptr[i];right=(right<<8)+ptr[i+width];}
        Unsigned raw=right-left;
        if(width<16)raw&=(Unsigned(1)<<(8*width))-1;
        return Count(raw%Unsigned(residue_modulus));
    }
};

Shape unrank(const Partitions& index,int weight,int k){
    Shape l{};int low=0;
    for(int r=rows;r>1;--r){
        int part=low,initial=index.below(r,weight,low);
        while((part+1)*r<=weight && index.below(r,weight,part+1)-initial<=k)++part;
        k-=index.below(r,weight,part)-initial;l[r-1]=part+rows-r;weight-=part;low=part;
    }
    l[0]=weight+rows-1;return l;
}

Count value(const Partitions& p,const std::vector<PrefixView>& in,int d,int j,int k){
    Shape shape=unrank(p,j*d,k);if(p.rank(shape,j*d)!=k)std::abort();
    Count sum=0;
    for(int stride=1;stride<=j;++stride){
        Strip<Partitions,PrefixView> strip(p,in[j-stride],shape,stride,(j-stride)*d);
        add(sum,strip.value(d,std::min(rows,j-stride)));
    }
    int inverse=0;
    while((inverse*(residue_modulus%j)+1)%j)++inverse;
    sum+=((sum%j)*inverse%j)*residue_modulus;
    if(sum%j)std::abort();
    return sum/j;
}
Count decimal_residue(const std::string& str){
    Count out=0;
    for(char ch:str){if(ch<'0'||ch>'9')std::abort();out=(10*out+ch-'0')%residue_modulus;}
    return out;
}
std::vector<PrefixView> previous(const Partitions& p,const fs::path& dir,int d,int limit){
    std::vector<PrefixView> out;
    for(int j=0;j<limit;++j){
        int n=p.prefix_size(std::min(j,rows),j*d);
        out.emplace_back(dir/("h"+std::to_string(j)+"-h"+std::to_string(d)+".bin"),n);
    }
    return out;
}
int main(int argc,char** argv){
    if(argc!=4)return 2;
    fs::path old=argv[1],dir=argv[2],manifest=argv[3];Partitions p(160);
    auto a=previous(p,dir,16,10),b=previous(p,old,10,16);
    for(int j=1;j<=9;++j){
        int n=p.prefix_size(j,16*j),tests=std::min(n,2048);
        std::mt19937 rng(440316+j);std::uniform_int_distribution<int> sample(0,n-1);
        for(int i=0;i<tests;++i){
            int k=tests==n?i:sample(rng);
            if(value(p,a,16,j,k)!=a[j][k]){std::cerr<<"source precursor mismatch "<<j<<' '<<k<<'\n';return 1;}
        }
        std::cout<<"source precursor "<<j<<" matched "<<tests<<std::endl;
    }
    std::ifstream f(manifest);std::string line;int accepted=0,covered=0;
    while(std::getline(f,line)){
        std::istringstream s(line);int first,n,k;std::string sh,th,sa,sb;
        if(!(s>>first>>n>>sh>>th>>k>>sa>>sb)||first!=covered)return 1;
        covered+=n;
        if(k<0)continue;
        if(k<first||k>=covered||value(p,a,16,10,k)!=decimal_residue(sa)||
            value(p,b,10,16,k)!=decimal_residue(sb)){
            std::cerr<<"sample mismatch "<<k<<'\n';return 1;
        }
        ++accepted;
    }
    std::cout<<"matched "<<accepted<<" source and target samples among "<<covered<<" streamed positions"<<std::endl;
}
