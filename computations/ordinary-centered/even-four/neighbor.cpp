// The last two exterior steps for J=2,...,7. Compile with C++17.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

using Z = __int128;
using Vec = std::vector<Z>;
constexpr int margin=45;

// Multiplicities of [r] E_k^(2h) at U_(2u), all 0<=u<end.
void add(Vec &out, int h, int r, int k, int sign) {
    int top=k*(2*h-k)+r-1;
    assert(top%2==0 && top/2 < (int)out.size());
    int l=top/2;
    Vec v(l+1);
    v[0]=1;
    for (int t=1;t<=k;++t) {
        for(int j=l;j>=2*h-k+t;--j) v[j]-=v[j-(2*h-k+t)];
        for(int j=t;j<=l;++j) v[j]+=v[j-t];
    }
    for(int j=0;j<=l;++j)
        out[l-j]+=sign*(v[j]-(j<r?0:v[j-r]));
}

Vec row(int h, int j) {
    Vec v((j+1)*h);
    add(v,h,j,j+1,1);
    add(v,h,2*h+1-j,j-2,-1);
    return v;
}

void test(int j) {
    int p=1;
    for(int k=2;k<=j+1;++k) p=std::lcm(p,k);
    int count=0;
    for(int h=j+1;h<=2*margin;++h) {
        Vec v=row(h,j);
        for (Z x:v) assert(x>=0);
    }
    for(int h=2*margin+1;h<=2*margin+p;++h) {
        std::vector<Vec> v;
        for(int t=0;t<=j;++t) v.push_back(row(h+t*p,j));
        for(int m=0;m<=j;++m) {
            auto certify=[&](int a,int left,int right, int offset=0) {
                // u=m h+a, h=1+a+b. Free a and b increase by p.
                Z f[8][8]{};
                for(int x=0;x<=(j-offset)*left;++x)
                  for(int y=0;y<=(j-offset-x)*right;++y)
                    f[x][y]=v[offset+x+y][m*(h+p*(offset+x+y))+a+x*p];
                for(int r=0;r<=(j-offset)*left;++r) {
                    Z g[8]{};
                    for(int y=0;y<=(j-offset-r)*right;++y) g[y]=f[0][y];
                    for(int s=0;s<=(j-offset-r)*right;++s) {
                        if(g[0]<0 || (r+s==j && g[0]!=0)) {
                            std::cerr<<"failed "<<j<<" "<<h<<" "<<m<<" "<<a<<" "
                                     <<left<<" "<<right<<" "<<r<<" "<<s<<"\n";
                            std::abort();
                        }
                        for(int y=0;y<j-offset-r-s;++y) g[y]=g[y+1]-g[y];
                    }
                    if (left) for(int x=0;x<j-offset-r;++x)
                        for(int y=0;y<=(j-offset-r-x-1)*right;++y)
                            f[x][y]=f[x+1][y]-f[x][y];
                }
                ++count;
            };
            for(int a=0;a<margin;++a) {
                certify(a,0,1);
                certify(h-1-a,1,0);
            }
            for(int a=margin;a<margin+p;++a) {
                int b=h-1-a;
                if (b>=margin) certify(a,1,1);
                else certify(a,1,1,1);
            }
        }
    }
    std::cout<<"J "<<j<<" period "<<p<<" progressions "<<count<<std::endl;
}
int main() {
    for(int j=2;j<=7;++j) test(j);
}
