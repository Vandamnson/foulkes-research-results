// Extract Weyl coefficients in a complementary rectangle.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

using namespace std;
using Z = __int128;
using List = vector<int>;

string decimal(Z val) {
    assert(val >= 0);
    if (!val) return "0";
    string out;
    while (val) {
        out.push_back(char('0'+val%10));
        val /= 10;
    }
    reverse(out.begin(),out.end());
    return out;
}

// Full symmetric algebra on the monomials of degree d. Each exponent
// vector of total N*d occurs only in symmetric degree N.
struct Weights {
    int n, d;
    List cap, stride, edge;
    vector<Z> table;

    Weights(List bound, int degree): n(bound.size()), d(degree),
        cap(bound), stride(n), edge(n) {
        int size=1;
        for(int i=n-1;i>=0;i--) {
            stride[i]=size;
            size*=1+((cap[i]+d-1)/d)*d;
        }
        // Every stride is 1 mod d. Only multiples of d are reachable.
        table.resize((size+d-1)/d);
        table[0]=1;
        generate(0,d,0);
    }

    void generate(int i,int rem,int step) {
        if(i==n) {
            if(rem==0) {
                assert(step>0 && step%d==0);
                extend(0,0,step/d);
            }
            return;
        }
        for(int x=0;x<=rem;x++) {
            edge[i]=x;
            generate(i+1,rem-x,step+x*stride[i]);
        }
    }

    void extend(int i,int offset,int step) {
        if(i==n-1) {
            int lo=(offset+edge[i]+d-1)/d, hi=(offset+cap[i])/d;
            for(int j=lo;j<=hi;j++) table[j]+=table[j-step];
            return;
        }
        for(int x=edge[i];x<=cap[i];x++)
            extend(i+1,offset+x*stride[i],step);
    }

    Z schur(const List& lam) const {
        assert((int)lam.size()==n);
        List p(n);
        iota(p.begin(),p.end(),0);
        Z answer=0;
        do {
            int sign=1, pos=0;
            for(int i=0;i<n;i++) {
                int u=lam[i]+p[i]-i;
                if(u<0) {sign=0;break;}
                assert(u<=cap[i]);
                pos+=u*stride[i];
                for(int j=0;j<i;j++)
                    if(p[j]>p[i]) sign=-sign;
            }
            if(sign) {
                assert(pos%d==0);
                answer+=sign*table[pos/d];
            }
        } while(next_permutation(p.begin(),p.end()));
        return answer;
    }
};

int main() {
    // Check agreement with two small values in examples.py.
    Z s0 = Weights({32,15,12},2).schur({30,12,12});
    Z t0 = Weights({33,32,13,12},3).schur({30,30,12,12});
    assert(s0==1 && t0==219);
    cout<<"control "<<decimal(s0)<<" "<<decimal(t0)<<endl;
    // b=39, a=38, lambda=(42^34,18^3,0).
    Z s=Weights({45,26,25,24},3).schur({42,24,24,24});
    Z t=Weights({46,45,26,25,24},4).schur({42,42,24,24,24});
    assert(s>0 && t>=s);
    cout<<"odd case b=39 S "<<decimal(s)<<" T "<<decimal(t)<<endl;
}
