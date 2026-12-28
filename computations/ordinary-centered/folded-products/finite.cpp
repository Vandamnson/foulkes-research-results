// Exact signed checks by modular arithmetic with sufficient width.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

template<int L> struct Number {
    std::uint64_t word[L]{};
    Number operator+(const Number& y) const {
        Number out;
        unsigned __int128 carry = 0;
        for (int i=0; i<L; ++i) {
            carry += word[i];
            carry += y.word[i];
            out.word[i] = static_cast<std::uint64_t>(carry);
            carry >>= 64;
        }
        return out;
    }
    Number operator-(const Number& y) const {
        Number out;
        unsigned __int128 carry = 1;
        for (int i=0; i<L; ++i) {
            carry += word[i];
            carry += ~y.word[i];
            out.word[i] = static_cast<std::uint64_t>(carry);
            carry >>= 64;
        }
        return out;
    }
    int compare(const Number& y) const {
        for (int i=L-1; i>=0; --i)
            if (word[i]!=y.word[i]) return word[i]>y.word[i] ? 1 : -1;
        return 0;
    }
};

struct Stats {
    std::uint64_t all=0, bad=0;
};

template<int L> using Poly = std::vector<Number<L>>;

template<int L>
Number<L> value(const Poly<L>& f, int i) {
    return i>=0 && i<int(f.size()) ? f[i] : Number<L>{};
}

// Given a reciprocal polynomial X of known degree, compute
// Y = X*(1-q^num)/(1-q^den) when Y is also a reciprocal polynomial.
template<int L>
void update(Poly<L>& x, Poly<L>& y, int num, int den) {
    int degree=int(x.size())-1+num-den;
    y.resize(degree+1);
    for (int i=0; i<=degree/2; ++i)
        y[i] = value(x,i) + value(y,i-den) - value(x,i-num);
    for (int i=0; i<(degree+1)/2; ++i)
        y[degree-i]=y[i];
    x.swap(y);
}


template<int L>
void check(Stats& t,const Poly<L>& a,const Poly<L>& prev,int n,int p,int d,int j) {
    int r=n*p+j*(d-j);
    if(r+1!=int(a.size())) std::abort();
    int N=n+p;
    int shift=(a.size()-prev.size())/2;
    if(!prev.empty() && a.size()!=prev.size()+2*shift)std::abort();
    auto mu=[&](int k) {
        int pos=(r-k)/2;
        return value(a,pos)+value(prev,pos-shift-1)-value(prev,pos-shift)-value(a,pos-1);
    };
    if(n+2*p+2>=64*L) std::abort();
    int cutoff=N;
    for(int k=r%2;k<=N-1;k+=2){
        auto v=mu(k);
        if (v.word[L-1] >> 63) {
            cutoff=0;break;
        }
        if (k>=2 && v.compare(mu(k-2))<0) cutoff=std::min(cutoff,k-1);
        if(k<N-1 && mu(2*N-2-k).compare(v)<0)cutoff=std::min(cutoff,N-1);
    }
    for(int k=N+((r-N)&1);k<=r;k+=2){
        auto v=mu(k);
        if (v.word[L-1] >> 63) {cutoff=0;break;}
    }
    ++t.all;
    if(cutoff!=N){
        ++t.bad;
        std::cout<<"exception "<<n<<" "<<p<<" "<<d<<" "<<j<<"\n";
    }
}
template<int L> void test(Stats& t,int n,int p) {
    Poly<L> u(1),f,b,scratch;
    u[0].word[0]=1;
    for(int i=1;i<=std::min(n,p);++i)update(u,scratch,n+p+1-i,i);
    check(t,u,{},n,p,0,0);
    for(int d=3;d<p;d+=2) {
        f=u;
        for(int j=1;j<=(d-1)/2;++j) {
            update(f,b,d+1-j,j);
            check(t,f,b,n,p,d,j);
        }
    }
}
int main() {
    Stats t;
    for(int N=14;N<110;++N) {
        for(int n=9;n<=N-5;++n){
            int p=N-n;
            if(n+2*p<125)test<2>(t,n,p);
            else if(n+2*p<189)test<3>(t,n,p);
            else test<4>(t,n,p);
        }
        if (N%10==0 || N==109)
            std::cout<<"through "<<N<<" products "<<t.all<<" losses "<<t.bad<<std::endl;
    }
}
