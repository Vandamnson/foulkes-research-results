// Independent ternary multiset counts for ranks 3..12 and odd gaps 23..12a-13.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Build with assertions enabled
#endif
using Z=mpz_class;
using Slots=std::array<Z,9>;
constexpr int maxa=12, gap=12*maxa-13, maxb=maxa+gap, bits=256;
static_assert(8*maxb<2048 && maxa+maxb+8*11+8 < bits);
Z shift(const Z& a,int n){return a<<(bits*n);}
Slots positive(int m){
    std::array<Slots,9> H{};
    H[0][0]=1;
    for(int z=1;z<=std::min(8,m);z++) for(int y=0;y<=m-z;y++)
        for(int s=z;s<=8;s++) for(int k=1;k<=s;k++)
            H[s][k]+=shift(H[s-z][k-1],y);
    Slots poly{};
    for(int k=1;k<=8;k++)
        poly[k]=shift(H[8][k]-H[7][k],1)+H[6][k]-H[7][k];
    return poly;
}
int main(){
    std::vector<Slots> T(maxb+1);
    for(int m=1;m<=maxb;m++)T[m]=positive(m);
    std::vector<std::vector<Z>> G(maxa+1,std::vector<Z>(maxb+1,1));
    for(int i=1;i<=maxa;i++)for(int j=1;j<=maxb;j++)
        G[i][j]=G[i-1][j]+shift(G[i][j-1],i);
    long long total=0,count=0,ties=0;
    for(int d=23;d<=gap;d+=2){
        long long labels=0,pairs=0,eq=0;
        for(int a=3;a<=maxa;a++){
            int b=a+d;
            if(d>12*a-13 || a*b<24)continue;
            Z J=0;
            for(int k=1;k<=8;k++){
                if(k<=b)J+=G[a][b-k]*T[a][k];
                if(k<=a)J-=G[a-k][b]*T[b][k];
            }
            Z out=J-shift(J,1);
            int end=(a*b-8)/2;
            Z ones=(shift(Z(1),end+2)-1)/(shift(Z(1),1)-1);
            Z data=out+(ones<<(bits-1));
            for(int j=8;j<=end;j++){
                unsigned long pos=(j+1)*bits;
                if(!mpz_tstbit(data.get_mpz_t(),pos+bits-1)){
                    std::cerr<<"negative "<<a<<' '<<b<<' '<<j<<'\n';return 1;
                }
                labels++;
                eq+=mpz_scan1(data.get_mpz_t(),pos)==pos+bits-1;
            }
            pairs++;
        }
        std::cout<<d<<" gap, pairs "<<pairs<<", labels "<<labels<<", ties "<<eq<<'\n';
        total+=labels; count+=pairs; ties+=eq;
    }
    std::cout<<"Totals "<<count<<" pairs, "<<total<<" labels, "<<ties<<" ties\n";
}
