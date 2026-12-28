// Full weight differences of fake degrees for shapes (y,x+1,1^t).
// Use arithmetic modulo 2^(64*L), with the bit count checked below.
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
    if (8*N+5*11 >= 5*64*L) std::abort();
    Poly<L> X(1),T,Q,scratch;
    X[0].word[0]=1;
    for (int t=1;t<=N-8;++t) {
        int A=N-1-t;
        update(X,scratch,A+1,t);
        if (t<3 || A%2==0) continue;
        T=X;
        for (int x=1;2*x<A;++x) {
            int y=A-x,d=y-x;
            update(T,scratch,y+1,x);
            if (x<3) continue;
            int H=x+t+1,W=y+t+1;
            int D=x*y+d-1+t*(x+y-1);
            int mid=D/2;
            Q.resize(mid+1);
            for (int j=0;j<=mid;++j)
                Q[j]=value(T,j)+value(Q,j-H)-value(T,j-N);
            ++s.triples;
            Number<L> last;
            std::uint64_t digest=0;
            bool sample=(N==18 || N==45 || N==99 || N==160 || N==201)
                       && (t==(N%2 ? 3:4) || t==N-8) && (x==3 || x==A/2);
            for (int j=mid;j>=d;--j) Q[j]=Q[j]-Q[j-d];
            for (int j=0;j<=mid;++j) {
                if (j>=W) Q[j]=Q[j]+Q[j-W];
                if(sample)digest=257*digest+Q[j].word[0];
                int cmp=Q[j].compare(last);
                if (cmp<0) {
                    std::cout<<"loss "<<t<<" "<<x<<" "<<y<<" "<<D-2*j<<std::endl;
                    if(t!=4 || x!=5 || y!=6 || D!=2*j) std::abort();
                }
                s.equal+=(cmp==0);
                ++s.checks;
                last=Q[j];
            }
            if(sample)std::cout<<"sample "<<t<<" "<<x<<" "<<y<<" "<<digest<<'\n';
        }
    }
}

int main(int argc,char** argv) {
    Stats s;
    int bound=argc>1 ? std::atoi(argv[1]) : 400;
    for (int N=11;N<=bound;++N) {
        switch((8*N+5*11)/320+1) {
            case 1:run<1>(N,s);break;
            case 2:run<2>(N,s);break;
            case 3:run<3>(N,s);break;
            case 4:run<4>(N,s);break;
            case 5:run<5>(N,s);break;
            case 6:run<6>(N,s);break;
            case 7:run<7>(N,s);break;
            case 8:run<8>(N,s);break;
            case 9:run<9>(N,s);break;
            case 10:run<10>(N,s);break;
            case 11:run<11>(N,s);break;
            case 12:run<12>(N,s);break;
            case 13:run<13>(N,s);break;
            case 14:run<14>(N,s);break;
            case 15:run<15>(N,s);break;
            case 16:run<16>(N,s);break;
            case 17:run<17>(N,s);break;
            case 18:run<18>(N,s);break;
            case 19:run<19>(N,s);break;
            default:std::abort();
        }
        if (N%25==0 || N==bound)
            std::cout<<"through "<<N<<" triples "<<s.triples
                     <<" coefficients "<<s.checks<<" ties "<<s.equal<<std::endl;
    }
}
