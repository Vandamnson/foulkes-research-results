// Verify hook steps at N=151..502 for second and third symmetric powers.
// All arithmetic is mod 2^576, with final signs exact by dimension.
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
using namespace std;

struct I {
    uint64_t a[9]{};
    I operator+(const I& x) const {
        I z;
        __uint128_t t=0;
        for (int j=0;j<9;++j) {
            t+=__uint128_t(a[j])+x.a[j];
            z.a[j]=uint64_t(t);
            t>>=64;
        }
        return z;
    }
    I operator-(const I& x) const {
        I z;
        __uint128_t t=1;
        for (int j=0;j<9;++j) {
            t+=__uint128_t(a[j])+~x.a[j];
            z.a[j]=uint64_t(t);
            t>>=64;
        }
        return z;
    }
    bool nonnegative() const {return !(a[8]>>63);}
};

int main() {
    constexpr int pad=2048;
    for(int r=2;r<=3;++r) {
        uint64_t count=0, coeff=0;
        for(int D=3; r+D<=502; D+=2) {
            if(r+D<151) continue;
            int d=r*(D-1);
            vector<I> buf(pad+70000), tmp(pad+70000);
            I *a=buf.data()+pad,*b=tmp.data()+pad;
            a[0].a[0]=1;
            for(int v=1;v<=r;++v) {
                for(int k=d;k>=D-1+v;--k) a[k]=a[k]-a[k-D+1-v];
                for(int k=v;k<=d;++k) a[k]=a[k]+a[k-v];
            }
            for(int k=d;k>0;--k) a[k]=a[k]-a[k-1];
            for(int u=1; u<=(D-3)/2;++u) {
                int t=D-u, m=r+t, h=(t-u+1)/2;
                int next=d+2*h;
                // Continue first differences by antisymmetry.
                for(int k=d/2+1;k<=next/2;++k) a[k]=I{}-a[d+1-k];
                for(int k=0;k<=next/2;++k) {
                    b[k]=a[k]+a[k-t-m-1]+b[k-u]+b[k-m]
                         -a[k-t]-a[k-m-1]-b[k-u-m];
                    if(r+u>30) {
                        if(!(b[k]-a[k-h]).nonnegative()) {
                            printf("FAIL r=%d D=%d u=%d k=%d\n",r,D,u,k);
                            return 1;
                        }
                        ++coeff;
                    }
                }
                if(r+u>30)++count;
                swap(a,b);
                d=next;
            }
        }
        printf("r=%d steps=%llu coefficients=%llu\n",r,
            static_cast<unsigned long long>(count),static_cast<unsigned long long>(coeff));
        fflush(stdout);
    }
}
