// Finite range for the three shifted hook characters.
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


#include <array>

struct Stats {
    std::uint64_t families[3]{}, tests=0, coefficients=0, narrow=0, fail=0;
};

template<int L> struct Half {
    std::vector<Number<L>> a;
    int d=-1;
    Number<L> read(int i) const {
        if(i<0 || i>d+1 || d<0) return {};
        if(i<=d/2) return a[i];
        if(2*i==d+1) return {};
        return Number<L>{}-a[d+1-i];
    }
    Number<L> at(int i) const {
        if(i<0 || i>d || d<0) return {};
        return a[i];
    }
    Number<L> mu(int j) const {
        if(j<0 || j>d) return {};
        return a[(d-j)/2];
    }
    void one() {
        d=0;
        a.resize(1);
        a[0].word[0]=1;
    }
    // Store coefficients of (1-q) times the palindromic product up to its middle.
    void update(const Half& x,int num,int den) {
        if(!num || x.d<0){d=-1;return;}
        d=x.d+num-den;
        if(d<0 || den<1) std::abort();
        int len=d/2+1;
        a.resize(len);
        for(int i=0;i<len;++i) {
            auto c=x.read(i);
            if(i>=num)c=c-x.read(i-num);
            if(i>=den)c=c+a[i-den];
            a[i]=c;
        }
    }
};

template<int L>
bool certify(const Half<L>& x,const Half<L>& y,int H,Stats& t,bool given) {
    if(x.d<0) return y.d<0;
    if(y.d>=0 && (x.d<y.d || (x.d-y.d)%2))std::abort();
    ++t.tests;
    if(!given && y.d>=0) {
        t.coefficients+=y.a.size();
        int diff=(x.d-y.d)/2;
        for(int i=0;i<=y.d/2;++i)
            if(x.a[i+diff].compare(y.a[i])<0)return false;
    }
    auto value=[&](int j) {return x.mu(j)-y.mu(j);};
    for(int j=x.d%2;j<H-1;j+=2) {
        auto a=value(j);
        if(j+2<H && a.compare(value(j+2))>0)return false;
        if(a.compare(value(2*H-2-j))>0)return false;
    }
    return true;
}

template<int L> struct Row {Half<L> A,Z;};

template<int L>
void run(int N, Stats& t) {
    if(8*N>=5*64*L)std::abort();
    Half<L> X,T,H;
    X.one();
    for(int r=1;r<=N-3;++r) {
        int D=N-r;
        H.update(X,D+1,r);
        std::swap(X,H);
        if(r<3 || D%2==0)continue;
        T=X;
        std::array<Row<L>,3> low;
        Row<L> top,zero;
        auto test=[&](int mode,int a,int b,const Row<L>& high,const Row<L>& small) {
            int core=mode==2 ? std::min(r+b+1,D) : std::min({r+a,D,r+D-a});
            ++t.families[mode];
            if(core<20 || N<95){++t.narrow;return;}
            int bound=2*N;
            // A of a reflected pair is a classified fake degree.
            bool first=certify(high.A,small.A,bound,t,mode==2);
            bool second=certify(high.Z,small.Z,bound,t,false);
            if(!first || !second) {
                ++t.fail;
                std::cout<<"exception "<<N<<" "<<r<<" "<<mode<<" "<<a<<" "<<b
                         <<" "<<first<<" "<<second<<std::endl;
            }
        };
        for(int j=0;2*j<=D+1;++j) {
            if(j) {
                H.update(T,D-j+1,j);
                std::swap(T,H);
            }
            if(2*j<D) {
                auto& row=low[j%3];
                row.A.update(T,D-j,N-j);
                row.Z.update(row.A,j,N-j+1);
                test(0,j,-1,row,zero);
                if(j>=1 && 2*j<=D-3)test(1,j,j-1,row,low[(j-1)%3]);
            }
            if(j>=2) {
                int a=D-j,b=j-2;
                top.A.update(T,j,N-a);
                top.Z.update(top.A,a,N-a+1);
                if(2*a>D)test(0,a,-1,top,zero);
                test(2,a,b,top,low[b%3]);
            }
        }
    }
}

#ifndef HOOK_LIBRARY
int main(int argc,char** argv){
    int start=argc>1 ? std::atoi(argv[1]) : 6;
    int stop=argc>2 ? std::atoi(argv[2]) : 502;
    Stats s;
    for(int N=start;N<=stop;++N) {
        switch((8*N)/320+1) {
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
            default:std::abort();
        }
        if(N%10==0 || N==stop)
            std::cout<<"through "<<N<<" singles "<<s.families[0]<<" steps "<<s.families[1]
                     <<" reflections "<<s.families[2]<<" narrow "<<s.narrow
                     <<" shifts "<<s.tests<<" comparisons "<<s.coefficients
                     <<" exceptions "<<s.fail<<std::endl;
    }
}
#endif
