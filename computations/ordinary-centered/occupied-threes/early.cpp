// The first two sites. Use 512-bit residues of the first differences.
#define FORMAL_LIBRARY
#include "../three-rectangle/finite.cpp"

using P=List<8>;
using Z=Number<8>;
std::uint64_t tests=0, comparisons=0, failures=0;
void test(int n,int i,int j,const P& f,std::vector<Z>& v){
    int N=n+i+j+3;
    int d=j-i;
    int den[]={n+i+3,n+j+3,i+2,j+2};
    int num[]={N-2,N-1,N,N+2,d};
    int degree=f.d-1;
    for(int a:num) degree+=a;
    for(int a:den) degree-=a;
    int limit=degree/2;
    if(degree<0)std::abort();
    ++tests;
    comparisons+=limit+1;
    v.resize(limit+1);
    for(int k=0;k<=limit;++k)v[k]=k>f.d?Z{}:f.a[std::min(k,f.d-k)];
    for(int a:num) for(int k=limit;k>=a;--k)v[k]=v[k]-v[k-a];
    for(int a:den) for(int k=a;k<=limit;++k)v[k]=v[k]+v[k-a];
    for(int k=0;k<=limit;++k)if(v[k].word[7]>>63) {
        if(++failures<=10)
            std::cout<<"failure n="<<n<<" i="<<i<<" j="<<j<<" k="<<k<<std::endl;
        break;
    }
}
int main(int argc,char**argv){
    int stop=argc>=2?std::atoi(argv[1]):700;
    if(stop>700 || stop<7)std::abort();
    P H,W,T;
    std::vector<Z> v;
    for(int N=7;N<=stop;++N){
        int B=N-3;
        int cutoff=N>=261?49:B;
        H.one();
        for(int a=1;a<=cutoff && 2*a<=B;++a){
            W.poly(H,B+1-a,a);
            std::swap(W,H);
            for(int n:{a,B-a}){
                if(n>=3 && (B-n)%2==1) {
                    T=H;
                    for(int i=0;2*i<B-n && i<=cutoff;++i){
                        int j=B-n-i;
                        if(i) {
                            W.poly(T,j+1,i);
                            std::swap(W,T);
                        }
                        if(B-std::max(n,j)<=cutoff)test(n,i,j,T,v);
                    }
                }
                if(2*a==B)break;
            }
        }
        if(N%50==0 || N==stop) std::cout<<"through "<<N<<" tests "<<tests
            <<" comparisons "<<comparisons<<" failures "<<failures<<std::endl;
    }
    if(failures)std::abort();
}
