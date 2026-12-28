// Direct checks before the infinite-range tests for n+u<=15.
#define FORMAL_LIBRARY
#include "../three-rectangle/finite.cpp"

using Poly=List<4>;
using Num=Number<4>;

void factor(Poly& P,int a,int b,Poly& tmp){
    tmp.poly(P,a,b);
    std::swap(P,tmp);
}
void gaussian(Poly& P,int x,int y,Poly& tmp){
    if(x>y)std::swap(x,y);
    for(int i=1;i<=x;++i)factor(P,y+i,i,tmp);
}
Num coeff(const Poly& p,int j) {
    if(j<0 || j>p.d)return {};
    return p.a[std::min(j,p.d-j)];
}
int main(int argc,char**argv){
    int V=argc>1 ? std::atoi(argv[1]) : 349;
    if(V<16 || V>349)std::abort();
    Totals t;
    Poly A,B,tmp;
    std::vector<Num> D;
    for(int r=3;r<=17;++r){
        for(int n=r-3;n<=r-1;++n) {
            const int h=3,s=2*r-n-h;
            for(int u=1;u<=15-n;++u){
                int i=u+s,W=n+i+h;
                int last=V;
                if(last<=u)continue;
                A.one();
                B.one();
                gaussian(A,n,i,tmp);
                gaussian(A,W,u,tmp);
                gaussian(B,n,i,tmp);
                gaussian(B,n+i+h,u,tmp);
                for(int v=u+1;v<=last;++v){
                    factor(A,W+v,v,tmp);
                    factor(B,n+v+s,v+s,tmp);
                    factor(B,W+v,n+v+s+h,tmp);
                    int shift=0;
                    int E=W;
                    if(E<=0 || A.d-B.d!=(s+h)*(v-u))std::abort();
                    int X=A.d+E;
                    D.resize(A.d+1);
                    for(int j=0;j<=A.d;++j)D[j]=coeff(A,j)-coeff(B,j-shift);
                    bool ok=true;
                    ++t.families[0];
                    for(int j=0;j<=A.d && 2*j<X;++j){
                        auto c=D[j];
                        if(X-j<=A.d)c=c-D[X-j];
                        if(c.word[3]>>63)ok=false;
                        ++t.comparisons;
                    }
                    // The tested exterior length is a lower bound.
                    for(int j=X/2;j<=A.d;++j){
                        auto c=D[j];
                        if(j<A.d)c=c-D[j+1];
                        if(c.word[3]>>63)ok=false;
                        ++t.tests;
                    }
                    if(!ok && ++t.failures<=15)
                        std::cout<<"failed "<<r<<" "<<n<<" "<<h<<" "<<u<<" "<<v<<" "<<s<<" "<<E<<std::endl;
                }
            }
        }
        if(r%5==0 || r==17)
            std::cout<<"through "<<r<<" short prefix "<<t.families[0]
                     <<" comparisons "<<t.comparisons<<" suffix "<<t.tests<<" failures "<<t.failures<<std::endl;
    }
}
