// Exact determinant mod 65521. The input is a square matrix of native uint16_t.
// A row entry changes at most n times by at most (65521-1)^2 each time.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

constexpr std::int64_t P = 65521;
using I = std::int64_t;
I reduce(I a) { return (a%P+P)%P; }
I inverse(I a) {
    I r=1;
    for(int i=P-2;i>0;i/=2,a=a*a%P) if(i%2) r=r*a%P;
    return r;
}
int main(int argc, char **argv) {
    if(argc!=2) return 1;
    const int n=std::stoi(argv[1]);
    if(n<=0 || n>5000) return 1;
    std::vector<std::vector<I>> rows(n,std::vector<I>(n));
    std::vector<std::uint16_t> raw(n);
    for(auto &r : rows) {
        if(!std::cin.read(reinterpret_cast<char*>(raw.data()),n*sizeof(raw[0]))) return 1;
        std::copy(raw.begin(),raw.end(),r.begin());
    }
    I det=1;
    for(int k=0;k<n;++k) {
        int i=k;
        while(i<n && !reduce(rows[i][k])) ++i;
        if(i==n) { std::cout<<"0\n"; return 0; }
        if(i!=k) { std::swap(rows[i],rows[k]); det=-det; }
        auto &v=rows[k];
        const I pivot=reduce(v[k]), inv=inverse(pivot);
        det=det*pivot%P;
        for(int j=k+1;j<n;++j) v[j]=reduce(v[j])*inv%P;
        for(int h=k+1;h<n;++h) {
            auto &w=rows[h];
            const I c=reduce(w[k]);
            for(int j=k+1;j<n;++j) w[j]-=c*v[j];
        }
    }
    std::cout<<reduce(det)<<'\n';
}
