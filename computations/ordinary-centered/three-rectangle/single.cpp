// One prefix, with the leading drop at the first coefficient removed.
#define FORMAL_LIBRARY
#include "finite.cpp"

int main(int argc,char **argv) {
    int stop=argc>1?std::atoi(argv[1]):700;
    if(stop>800)std::abort();
    Totals t;
    for(int N=2;N<=stop;++N){
        List<8> F,T,P;
        F.one();
        for(int k=1;2*k<=N;++k){
            if(N>=260 && k>=53)break;
            T.poly(F,N-k+1,k);
            std::swap(T,F);
            if(k<17) continue;
            int b=N-k+1;
            P.d=F.d+1-b;
            if(P.d<3*b)std::abort();
            P.a.resize(F.a.size());
            if(F.a.size()<3)std::abort();
            bool ok=true;
            for(int l=0;l<int(P.a.size());++l){
                auto c=F.a[l];
                if(l)c=c-F.a[l-1];
                if(l>=b)c=c+P.a[l-b];
                P.a[l]=c;
                if(l<2)continue;
                int j=2*l<=P.d ? l-1 : P.d-l-1;
                auto diff=c-P.a[j];
                if(diff.word[7]>>63)ok=false;
                ++t.comparisons;
            }
            ++t.tests;
            if(!ok){
                if(++t.failures<24)std::cout<<"failure "<<N<<" "<<k<<std::endl;
            }
        }
        if(N%100==0 || N==stop)
            std::cout<<"through "<<N<<" tests "<<t.tests<<" comparisons "<<t.comparisons
                     <<" failures "<<t.failures<<std::endl;
    }
}
