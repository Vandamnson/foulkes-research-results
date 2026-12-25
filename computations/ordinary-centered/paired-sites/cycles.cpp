// Independent calculation of the five-letter coefficient in Section 7.
// Sorted positive weights are visited in increasing total degree.
// Use Clang or GCC, with signed 128-bit integers and checked addition.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

using Z = __int128;
using Weight = array<int,5>;
constexpr int N=20, H=15;
int C[31][5];

int index_of(const Weight &w) {
    // w[0] <= 2. The four remaining sorted digits use combinatorial rank.
    return w[0]*C[30][4]+C[w[1]][1]+C[w[2]+1][2]+C[w[3]+2][3]+C[w[4]+3][4];
}

void increment(Z &a, Z b, int sign=1) {
    Z tmp;
    bool overflow = sign == 1 ? __builtin_add_overflow(a,b,&tmp)
                              : __builtin_sub_overflow(a,b,&tmp);
    assert(!overflow);
    a=tmp;
}

struct Block {
    // For each site count t, the sum of the two row exponents is known.
    // Store just the smaller one, and reserve one contiguous segment per t.
    array<int,N+1> base{}, lo{}, hi{};
    vector<Z> values;
    void allocate(int sum) {
        int len=0;
        for(int t=0;t<=N;++t) {
            int y=sum-3*t;
            lo[t]=max(0,y-H-1);
            hi[t]=y<0 ? -1 : min(H,y/2);
            base[t]=len-lo[t];
            len+=max(0,hi[t]-lo[t]+1);
        }
        values.resize(len);
    }
    Z &at(int t,int b) {
        assert(t>=0 && t<=N && lo[t]<=b && b<=hi[t]);
        return values[base[t]+b];
    }
};

void monomials(vector<Weight> &out, Weight &v, int i, int degree) {
    if(i==4) {
        v[i]=degree;
        out.push_back(v);
        return;
    }
    for(int a=0;a<=degree;++a) {
        v[i]=a;
        monomials(out,v,i+1,degree-a);
    }
}

int main() {
    for(int i=0;i<=30;++i) {
        C[i][0]=1;
        for(int j=1;j<=min(i,4);++j) C[i][j]=C[i-1][j]+C[i-1][j-1];
    }
    vector<Weight> weights[3*N+2*H+2];
    vector<Block> cache(3*C[30][4]);
    for(int a=0;a<=2;++a)
    for(int b=a;b<=26;++b)
    for(int c=b;c<=26;++c)
    for(int d=c;d<=26;++d)
    for(int e=d;e<=26;++e) {
        int s=a+b+c+d+e;
        if(s<=3*N+2*H+1) weights[s].push_back({a,b,c,d,e});
    }
    vector<Weight> basis[3];
    Weight z{};
    for(int i=0;i<3;++i) monomials(basis[i],z,0,3+i);
    long long states=0;
    for(int s=0;s<=3*N+2*H+1;++s) for(auto w:weights[s]) {
        Block &res=cache[index_of(w)];
        assert(res.values.empty());
        res.allocate(s);
        states+=res.values.size();
        if(res.hi[0]>=res.lo[0]) {
            // Relation series at zero sites, via inclusion-exclusion for
            // splitting w between the two letters.
            for(int b=res.lo[0];b<=res.hi[0];++b) for(int mask=0;mask<32;++mask) {
                int j=b, parity=s;
                for(int i=0;i<5;++i) if(mask & (1<<i)) {
                    j-=w[i]+1;
                    ++parity;
                }
                if(j>=0) increment(res.at(0,b),C[j+4][4],parity%2 ? -1 : 1);
            }
        }
        for(int i=0;i<3;++i) for(auto v:basis[i]) {
            int top=N;
            for(int k=0;k<5;++k) if(v[k]) top=min(top,w[k]/v[k]);
            if(i) top=min(top,H+1);
            for(int j=1;j<=top;++j) {
                Weight u=w;
                for(int k=0;k<5;++k) u[k]-=j*v[k];
                sort(u.begin(),u.end());
                const Block &src=cache[index_of(u)];
                for(int t=j;t<=min(N,s/3);++t) {
                    if(res.lo[t]>res.hi[t]) continue;
                    int row_sum=s-3*t;
                    auto read_value=[&](int b) {
                        assert(b>=src.lo[t-j] && b<=src.hi[t-j]);
                        return src.values[src.base[t-j]+b];
                    };
                    for(int b=res.lo[t];b<=res.hi[t];++b) {
                        int a=row_sum-b;
                        Z &x=res.at(t,b);
                        if(i==0) increment(x,read_value(b));
                        if(i==1) {
                            int sign=(j%2) ? 1 : -1;
                            if(a>=j) increment(x,read_value(min(a-j,b)),sign);
                            if(b>=j) increment(x,read_value(b-j),sign);
                        }
                        if(i==2 && b>=j) increment(x,read_value(b-j));
                    }
                }
            }
        }
        for(int t=1;t<=N;++t) for(int b=res.lo[t];b<=res.hi[t];++b) {
            Z &x=res.at(t,b);
            assert(x%t==0);
            x/=t;
        }
    }
    Weight pi={0,1,2,3,4};
    Z answer=0;
    do {
        Weight w={22,22,22,22,2};
        int sign=1;
        for(int i=0;i<5;++i) {
            w[i]+=pi[i]-i;
            for(int j=0;j<i;++j) if(pi[j]>pi[i]) sign=-sign;
        }
        sort(w.begin(),w.end());
        if(w[0]<0) continue;
        Block &res=cache[index_of(w)];
        increment(answer,res.at(N,H),sign);
        increment(answer,res.at(N,H-1),-sign);
    } while(next_permutation(pi.begin(),pi.end()));
    assert(answer>=0 && answer<=1000000000000LL);
    cout<<"states "<<states<<" a=19 b=20 target "<<(long long)answer<<'\n';
    assert(answer==14413839);
}
