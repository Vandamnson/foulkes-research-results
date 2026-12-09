// Compare exact coefficients against the original, unoptimized signed-strip
// recurrence from Peng. Compile with a pinned upstream plethysm.hpp on -I.
#define FOULKES_ROWS 10
#define FOULKES_MOD107
#include "plethysm.hpp"
#include <filesystem>
#include <fstream>
#include <random>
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
int main(int argc,char** argv){
    if(argc<2 || argc>3)return 2;
    fs::path dir=argv[1];int samples=argc==3?std::stoi(argv[2]):1024;
    Partitions p(150);
    for(int d:{15,10}){
        std::vector<PrefixView> inputs;
        for(int j=0;j<=150/d;++j){
            auto stem=dir/("h"+std::to_string(j)+"-h"+std::to_string(d));
            int n=p.prefix_size(std::min(j,rows),j*d);
            const bool completed=fs::exists(stem.string()+".done");
            if(completed)inputs.emplace_back(stem.string()+".bin",n);
            else {
                if(j*d!=150 || !fs::exists(stem.string()+".part"))break;
                std::ifstream receipt(stem.string()+".progress");
                std::string tag;receipt>>tag>>n;
                if(!receipt || tag!="FH3" || n<1)break;
                inputs.emplace_back(stem.string()+".part",n,16);
            }
            if(j==0){if(inputs[j][0]!=1)std::abort();continue;}
            std::mt19937 engine(40117+d*100+j);
            std::uniform_int_distribution<int> pick(0,n-1);
            int num=std::min(n,samples),inverse=0;
            while((inverse*(residue_modulus%j)+1)%j)++inverse;
            for(int i=0;i<num;++i){
                int k=n<=samples?i:pick(engine);
                Shape l=unrank(p,j*d,k);
                if(p.rank(l,j*d)!=k)std::abort();
                Count sum=0;
                for(int s=1;s<=j;++s) {
                    Strip<Partitions,PrefixView> strip(p,inputs[j-s],l,s,(j-s)*d);
                    add(sum,strip.value(d,std::min(rows,j-s)));
                }
                sum+=((sum%j)*inverse%j)*residue_modulus;
                if(sum%j || sum/j!=inputs[j][k]){
                    std::cerr<<"mismatch inner "<<d<<" outer "<<j<<" rank "<<k<<'\n';return 1;
                }
            }
            std::cout<<(completed?"matches ":"partial matches ")<<d<<' '<<j<<' '<<num<<std::endl;
        }
    }
}
