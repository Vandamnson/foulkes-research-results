// Hook differences, including scalar compensation.
// Use arithmetic modulo 2^(64*L), with the bit count checked below.
#include <algorithm>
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
    std::uint64_t triples=0, checks=0, scalar=0;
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
void run(int N, Stats& s) {
    if ((N<=150 ? 2*N : 9*30)+3>=64*L) std::abort();
    Poly<L> X(1),T,A,B,scratch;
    X[0].word[0]=1;
    // X = Gaussian at the smaller of r,D. Allow each orientation once.
    for(int h=1;h<=N/2 && (N<=150 || h<=30);++h) {
        update(X,scratch,N+1-h,h);
        for(int r : {h,N-h}) {
            int D=N-r;
            if (r<2 || D<5 || D%2==0) continue;
            // The double-count at r=D is avoided by breaking after this iteration.
            T=X;
            B=T;
            update(B,scratch,D,N);
            for(int u=1;2*u+3<=D;++u) {
                int v=D-u;
                if (N>150 && u+std::min(r,v)>30) break;
                update(T,scratch,v+1,u);
                A=T;
                update(A,scratch,v,r+v);
                int degree=(int)A.size()-1;
                int shift=(v-u+1)/2;
                if(degree!=int(B.size())-1+2*shift)std::abort();
                ++s.triples;
                Number<L> prev, prev2;
                bool sample=(N==31 || N==82 || N==133 || N==201 || N==500)
                             && (r==(N%2 ? 2:3) || D==13) && (u==1 || u==5);
                std::uint64_t digest=0;
                for(int i=0;i<=degree/2;++i) {
                    auto a=A[i], b=value(B,i-shift);
                    if(a.compare(b)<0)std::abort();
                    auto c=a-b;
                    if(c.compare(prev)<0) {
                        if(2*i!=degree || c.compare(prev2)<0)std::abort();
                        ++s.scalar;
                    }
                    if(sample)digest=257*digest+c.word[0];
                    ++s.checks;
                    prev2=prev;
                    prev=c;
                }
                if(sample)std::cout<<"sample "<<r<<" "<<u<<" "<<v<<" "<<digest<<'\n';
                B.swap(A);
            }
            if(r==D) break;
        }
    }
}

int main() {
    Stats s;
    for (int N=7;N<=500;++N) {
        if(N<=60)run<2>(N,s);
        else if(N<=120)run<4>(N,s);
        else run<5>(N,s);
        if (N%50==0)
            std::cout<<"through "<<N<<" triples "<<s.triples
                     <<" coefficients "<<s.checks<<" scalar losses "<<s.scalar<<std::endl;
    }
}
