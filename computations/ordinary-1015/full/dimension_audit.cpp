// Full integer dimension identities and a second direct coefficient comparison.
// Uses GMP. This implementation enumerates partitions without ranks or unranking.
#include <algorithm>
#include <array>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <gmp.h>
#include <iostream>
#include <stdexcept>
#include <string>

using U128 = unsigned __int128;
using Shape = std::array<int,10>;

class Integer {
public:
    mpz_t z;
    Integer() { mpz_init(z); }
    ~Integer(){ mpz_clear(z); }
    Integer(const Integer&) = delete;
    void set(U128 v) { mpz_import(z, 1, -1, sizeof(v), 0, 0, &v); }
};

class Table {
    std::ifstream stream;
    U128 previous=0, mask;
    size_t entries;
    int width;
public:
    Integer sum, group;
    Table(const std::filesystem::path& path, int bytes)
        :stream(path, std::ios::binary),mask(bytes==16?~U128(0):(U128(1)<<(8*bytes))-1),
         entries(std::filesystem::file_size(path)/bytes-1),width(bytes) {
        stream.exceptions(std::ios::failbit|std::ios::badbit);
        stream.read(reinterpret_cast<char*>(&previous), width);
        if(previous || std::filesystem::file_size(path)!=(entries+1)*width)
            throw std::runtime_error("invalid prefix table");
    }
    U128 next(size_t index) {
        if(index>=entries) return 0;
        U128 v=0;
        stream.read(reinterpret_cast<char*>(&v), width);
        U128 value=(v-previous)&mask;
        previous=v;
        return value;
    }
    void check(int inner,int outer) {
        Integer denominator,expected;
        mpz_set_ui(denominator.z,1);
        for(int i=1;i<10;++i) for(int j=0;j<i;++j)
            mpz_mul_ui(denominator.z,denominator.z,i-j);
        if(!mpz_divisible_p(sum.z,denominator.z)) throw std::runtime_error("nonintegral dimension");
        mpz_divexact(sum.z,sum.z,denominator.z);
        mpz_bin_uiui(expected.z,inner+9,9);
        mpz_add_ui(expected.z,expected.z,outer-1);
        mpz_bin_ui(expected.z,expected.z,outer);
        if(mpz_cmp(sum.z,expected.z)) throw std::runtime_error("wrong exact GL(10) dimension");
        std::cout<<"h"<<outer<<"[h"<<inner<<"] exact GL(10) dimension ";
        mpz_out_str(stdout,10,sum.z); std::cout<<std::endl;
    }
};

struct PairAudit {
    Table &a,&b;
    Shape beta{};
    Shape largest_a_shape{},largest_b_shape{};
    U128 largest_a=0,largest_b=0;
    size_t n=0;
    std::array<std::array<int,5>,11> counts{};
    Integer bottom,top,coefficient;
    PairAudit(Table& source, Table& target):a(source),b(target){}

    void visit(int row,int remaining,int minimum){
        if(row>1){
            for(int k=minimum;k<=remaining/(row+1);++k){
                beta[row]=k+9-row;
                visit(row-1,remaining-k,k);
            }
            return;
        }
        // Separate the 28 bottom Vandermonde factors, shared by this group,
        // from the 17 factors involving the first two rows.
        mpz_set_ui(bottom.z,1);
        uint64_t product=1;
        int factors=0;
        for(int i=2;i<10;++i) for(int k=i+1;k<10;++k){
            product*=beta[i]-beta[k];
            if(++factors==8){mpz_mul_ui(bottom.z,bottom.z,product);product=1;factors=0;}
        }
        mpz_mul_ui(bottom.z,bottom.z,product);
        mpz_set_ui(a.group.z,0);mpz_set_ui(b.group.z,0);
        int len=10;
        while(len>2 && beta[len-1]==10-len)--len;
        for(int k=minimum;k<=remaining/2;++k){
            beta[0]=remaining-k+9; beta[1]=k+8;
            U128 left=a.next(n),right=b.next(n);++n;
            if(left>largest_a){largest_a=left;largest_a_shape=beta;}
            if(right>largest_b){largest_b=right;largest_b_shape=beta;}
            int category=left>right?4:left==right?(left?1:0):left?3:2;
            ++counts[k?len:1][category];
            if(!left && !right)continue;
            uint64_t first=1,second=1;
            for(int lower=2;lower<10;++lower){
                first*=beta[0]-beta[lower]; second*=beta[1]-beta[lower];
            }
            // Each factor is at most 159. Thus eight factors fit in 64 bits
            // and the seventeen-factor top Vandermonde fits in 128 bits.
            top.set(U128(first)*second*(beta[0]-beta[1]));
            coefficient.set(left);mpz_addmul(a.group.z,top.z,coefficient.z);
            coefficient.set(right);mpz_addmul(b.group.z,top.z,coefficient.z);
        }
        mpz_addmul(a.sum.z,bottom.z,a.group.z);
        mpz_addmul(b.sum.z,bottom.z,b.group.z);
    }
    void print_largest(const char* which,U128 value,const Shape& shape){
        coefficient.set(value);
        std::cout<<which<<" maximum ";
        mpz_out_str(stdout,10,coefficient.z);
        std::cout<<" at";
        for(int i=0;i<10 && shape[i]>9-i;++i)std::cout<<' '<<shape[i]-9+i;
        std::cout<<'\n';
    }
};

int main(int argc,char** argv){
    try{
        if(argc!=7)throw std::runtime_error("usage: dimension_audit source.bin bytes source_outer target.bin bytes target_outer");
        int aw=std::stoi(argv[2]),ao=std::stoi(argv[3]),bw=std::stoi(argv[5]),bo=std::stoi(argv[6]);
        if(ao<=0||bo<=0||ao*15!=bo*10||ao*15>150)throw std::runtime_error("incompatible degrees");
        for(int w:{aw,bw})if(w!=1&&w!=2&&w!=4&&w!=8&&w!=16)throw std::runtime_error("invalid storage width");
        Table a(argv[1],aw),b(argv[4],bw);PairAudit audit(a,b);
        audit.visit(9,ao*15,0);
        a.check(15,ao);b.check(10,bo);
        std::cout<<"rows both_zero equal_positive target_only both_positive_strict violations\n";
        for(int len=1;len<=10;++len){
            std::cout<<len;
            for(int v:audit.counts[len])std::cout<<' '<<v;
            std::cout<<'\n';
        }
        std::cout<<"total "<<audit.n<<std::endl;
        audit.print_largest("source",audit.largest_a,audit.largest_a_shape);
        audit.print_largest("target",audit.largest_b,audit.largest_b_shape);
        if(ao==10 && std::any_of(audit.counts.begin(),audit.counts.end(),
            [](const auto& counts){return counts[4]!=0;}))throw std::runtime_error("Foulkes inequality failed");
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
