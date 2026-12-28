// Short multiplicities below N = 270, in the proof's notation.
// C++17 with unsigned __int128. All coefficients are represented modulo
// 2^(64*L). The proof bounds both nonnegative integers in each comparison.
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
    std::uint64_t triples=0, checks=0, equal=0;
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
    if (8*N + 5*17 > 5*64*L) std::abort();
    Poly<L> X(1), T, scratch, F, G;
    X[0].word[0]=1;
    for (int t=1; t<=N-11; ++t) {
        int A=N-t;
        update(X,scratch,A+1,t);  // X = Gaussian(N,t)
        if (t<4 || A%2==0) continue;
        T=X;
        for (int u=1; 2*u+3<=A; ++u) {
            int v=A-u, d=v-u, H=u+t+1;
            update(T,scratch,v+1,u);  // T = Gaussian(N,t)*Gaussian(A,u)
            if (u<4) continue;
            ++s.triples;
            int D=t*A+u*v+t+d-1;
            int stop=D/2;
            F.resize(stop+1);
            G.resize(stop+1);
            for (int i=0; i<=stop; ++i) {
                F[i]=value(T,i)+value(F,i-A);
                G[i]=value(T,i)+value(G,i-H);
            }
            int mid=N/3;
            if ((N-mid)%2==0) ++mid;
            bool sample=(N==26 || N==63 || N==110 || N==150 || N==183 ||
                         N==220 || N==269)
                   && ((t==mid && u==(A-3)/2) || (t==N-11 && u==4) ||
                       (t==(N%2 ? 4:5) && u==4));
            std::uint64_t digest=0;
            // Multiplicity at j = D-2*i, for 0 <= j < N.
            for (int i=stop; i>=0 && D-2*i<N; --i) {
                int k=i-t;
                auto left = F[i]+value(F,i-N-d)+value(G,k-1)+value(G,k-v);
                auto right = value(F,i-N)+value(F,i-d)+value(G,k)+value(G,k-v-1);
                if (sample) digest=257*digest + (left.word[0]-right.word[0]);
                ++s.checks;
                int sign=left.compare(right);
                s.equal += sign==0;
                if (sign<0) {
                    std::cerr << "negative at N,t,u,j = " << N << ' ' << t
                              << ' ' << u << ' ' << D-2*i << '\n';
                    std::exit(1);
                }
            }
            if (sample)
                std::cout << "sample " << N << ' ' << t << ' ' << u << ' '
                          << digest << '\n';
        }
    }
}

int main() {
    Stats s;
    for (int N=15; N<270; ++N) {
        switch ((8*N+5*17+319)/320) {
            case 1: run<1>(N,s); break;
            case 2: run<2>(N,s); break;
            case 3: run<3>(N,s); break;
            case 4: run<4>(N,s); break;
            case 5: run<5>(N,s); break;
            case 6: run<6>(N,s); break;
            case 7: run<7>(N,s); break;
            default: std::abort();
        }
        if (N%50==0 || N==269)
            std::cout << "through " << N << " triples " << s.triples
                      << " short multiplicities " << s.checks
                      << " zero " << s.equal << std::endl;
    }
}
