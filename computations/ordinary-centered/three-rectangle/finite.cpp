// Formal products in reflection and contiguous steps.
// Compile with a C++17 compiler. Compare signed differences modulo a power of two.
#define HOOK_LIBRARY
#include "../first-site/finite.cpp"

struct Totals {
    std::uint64_t families[2]{}, tests=0, comparisons=0, failures=0;
};
template<int L> struct List {
    using Z=Number<L>;
    std::vector<Z> a;
    int d=0;
    void one(){
        a.assign(1,Z{});
        a[0].word[0]=1;
        d=0;
    }
    // Update a palindromic polynomial by [num]/[den].
    void poly(const List& x,int num,int den){
        d=x.d+num-den;
        if(d<0 || num<1 || den<1) std::abort();
        const int len=d/2+1;
        a.resize(len);
        auto at=[&](int i) -> Z {
            if(i<0 || i>x.d) return {};
            return x.a[std::min(i,x.d-i)];
        };
        for(int k=0;k<len;++k) {
            auto c=at(k);
            if(k>=num)c=c-at(k-num);
            if(k>=den)c=c+a[k-den];
            a[k]=c;
        }
    }
    // Update by [num]/[den] and compare the coefficients required with b=den.
    bool check(const List& x,int num,int den,Totals& t){
        d=x.d+num-den;
        const int len=(d+den-1)/2+1;
        if(d<0 || len>int(x.a.size()) || num<1 || den<1) std::abort();
        a.resize(len);
        ++t.tests;
        t.comparisons+=len-1;
        bool good=true;
        for(int k=0;k<len;++k) {
            auto c=x.a[k];
            if(k>=num)c=c-x.a[k-num];
            if(k>=den)c=c+a[k-den];
            a[k]=c;
            if(k) {
                int j=2*k<=d ? k-1 : d-k-1;
                auto diff=j<0 ? c : c-a[j];
                if(diff.word[L-1]>>63) good=false;
            }
        }
        return good;
    }
};
template<int L>
void test_products(int B,Totals& t,int stop,int small){
    const int cutoff=B+2>=260?49:B;
    List<L> binomial,temp,T,F,W,P,Q;
    binomial.one();
    for(int c=1;2*c<=B && c<=cutoff;++c){
        temp.poly(binomial,B+1-c,c);
        std::swap(temp,binomial);
        for(int n:{c,B-c}){
            T=binomial;
            for(int x=1;2*x<=B-n && x<=cutoff;++x){
                int y=B-n-x;
                temp.poly(T,y+1,x);
                std::swap(temp,T);
                int S=B-std::max(n,y);
                if(S<small || S>cutoff)continue;
                for(int type=0;type<2;++type){
                    if(type==0 && x==y)continue;
                    if(type==1 && x<2)continue;
                    const int i=type?y:x,j=type?x:y;
                    F=T;
                    int m=1;
                    if(type==1)m=2;
                    for(int h=1;h<=4 && B+h<=stop;++h) {
                        if(B+h>=260 && S>=50) break;
                        W.poly(F,B+h,n+i+h);
                        std::swap(F,W);
                        if(h<=m)continue;
                        ++t.families[type];
                        auto result=[&](bool ok,int k){
                            if(ok)return;
                            if(++t.failures<30)
                                std::cout<<"failure "<<n<<" "<<i<<" "<<j<<" "<<h<<" "<<k<<" S "<<S<<std::endl;
                        };
                        if(type==0) {
                            result(P.check(F,1,n+j+h,t),h);
                            for(int k=h-1;k>=1;--k){
                                result(Q.check(P,n+i+k+1,n+j+k,t),k);
                                std::swap(P,Q);
                            }
                        } else {
                            result(P.check(F,1,i+1,t),-1);
                            result(Q.check(P,j,n+i+h+1,t),-2);
                        }
                    }
                }
            }
            if(2*c==B)break;
        }
    }
}
#ifndef FORMAL_LIBRARY
int main(int argc,char**argv){
    const int start=argc>1?std::atoi(argv[1]):3;
    const int stop=argc>2?std::atoi(argv[2]):700;
    const int small=argc>3?std::atoi(argv[3]):16;
    if(start<3 || stop>800 || small<1)std::abort();
    Totals t;
    for(int B=start;B<=stop-2;++B){
        int words=B+4>=260 ? 8 : (8*(B+4)/5+85)/64+1;
        switch(words){
            case 2:test_products<2>(B,t,stop,small);break;
            case 3:test_products<3>(B,t,stop,small);break;
            case 4:test_products<4>(B,t,stop,small);break;
            case 5:test_products<5>(B,t,stop,small);break;
            case 6:test_products<6>(B,t,stop,small);break;
            case 7:test_products<7>(B,t,stop,small);break;
            case 8:test_products<8>(B,t,stop,small);break;
            default:std::abort();
        }
        if(B%10==0 || B==stop-2)
            std::cout<<"through "<<B<<" reflections "<<t.families[0]
                     <<" moves "<<t.families[1]<<" tests "<<t.tests
                     <<" comparisons "<<t.comparisons<<" failures "<<t.failures<<std::endl;
    }
}
#endif
