// Direct checks at the two thin ranges, before the one-parameter estimates apply.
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
int main(){
    const int V=349;
    Totals t;
    Poly A,B,tmp;
    std::vector<Num> D;

    for(int r=2;r<=51;++r){
        const int data[7][4]={{3,r+1,r+2,-r-1},{4,r,r+3,-r-3},
                              {3,r-1,r+5,-r-11},{4,r-1,r+5,-r-15},
                              {3,r-1,0,0},{3,r,0,0},{3,r+1,0,0}};
        for(auto& row:data) {
            auto [g,m,M,beta]=row;
            int n=m-1,H=g-1,K=M-H;
            bool image=M==0;
            if(!n || n>49 || (image && r<3))continue;
            int bound=image ? 2*r-n : K;
            for(int u=1;u<=15;++u)for(int s=image ? bound:0;s<=bound;++s){
                int h=s?g:H,i=u+s,W=n+i+h;
                int last=n+u<=15 ? V : image ? u : 15-i;
                if(last<=u)continue;
                if(n+u<=15 && (W>37 || W<4))std::abort();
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
                    int shift=(s && !image)?v-u:0;
                    int E=image ? W : (M-1)*u+M*M+2*m*K-m+beta+1-(m+1)*s+(s?K-s:M-g)*v;
                    if(E<=0 || A.d-B.d!=(s+h)*(v-u))std::abort();
                    int X=A.d+E;
                    D.resize(A.d+1);
                    for(int j=0;j<=A.d;++j)D[j]=coeff(A,j)-coeff(B,j-shift);
                    bool ok=true;
                    ++t.families[n+u<=15?0:1];
                    for(int j=0;j<=A.d && 2*j<X;++j){
                        auto c=D[j];
                        if(X-j<=A.d)c=c-D[X-j];
                        if(c.word[3]>>63)ok=false;
                        ++t.comparisons;
                    }
                    // Only in the interior is the exterior length a lower bound.
                    if(!s || image)for(int j=X/2;j<=A.d;++j){
                        auto c=D[j];
                        if(j<A.d)c=c-D[j+1];
                        if(c.word[3]>>63)ok=false;
                        ++t.tests;
                    }
                    if(!ok && ++t.failures<=15)
                        std::cout<<"failed "<<r<<" "<<g<<" "<<m<<" "<<u<<" "<<v<<" "<<s<<" "<<E<<std::endl;
                }
            }
        }
        if(r%5==0 || r==51)
            std::cout<<"through "<<r<<" short prefix "<<t.families[0]<<" short sum "<<t.families[1]
                     <<" comparisons "<<t.comparisons<<" suffix "<<t.tests<<" failures "<<t.failures<<std::endl;
    }
    return int(t.failures>0);
}
