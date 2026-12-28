// Four fixed Gaussian indices in the neighboring-site calculation.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <utility>
#include <vector>

using namespace std;
using Z=__int128;
using Vec=vector<Z>;
struct Ray { int x,y,z=0; };
Ray operator+(Ray a,Ray b) {return {a.x+b.x,a.y+b.y,a.z+b.z};}
Ray operator*(int n,Ray a) {return {n*a.x,n*a.y,n*a.z};}
using Cone=array<Ray,3>;
using Pair=pair<int,int>;
using Term=pair<int,vector<Pair>>;
using Sum=vector<Term>;
struct Form { int a,b,c,t; }; // a I + b H + c u + t
int value(Form f,Ray v) {return f.a*v.x+f.b*v.y+f.c*v.z;}
int dot(Pair l,Ray v) {return l.first*v.x+l.second*v.y;}

struct Check {
    bool P;
    int k,i0,deg=0,period=1;
    vector<Form> walls;
    set<Pair> lines;
    int cones=0;
    long long progressions=0,growth=0;
    map<Pair,vector<long long>> cache;
    int maxn=0,maxh=0,maxu=0;

    Sum character(int I,int H) const {
        int i=i0+I,n=i+k,D=2*H+1,N=D+n-1,r=k*(N+3)-2*n+3;
        auto B=[](int j) {return Pair{1,j-1};};
        if(P) return {
          {1,{B(3),B(n-1),{k-3,i},{k,N}}},
          {-1,{B(3),{k-2,i},{k,N+1}}},
          {1,{B(r),{k,i}}}};
        if(k==3) return {
          {1,{B(3),{2,i},{4,N}}},
          {-1,{B(D+2),B(r),{3,i}}},
          {-1,{B(3),{2,N+1}}}};
        return {
          {1,{B(3),B(n-1),{3,N}}},
          {-1,{B(3),B(D+2),{2,N+1}}}};
    }

    vector<int> cuts(int I,int H) {
        vector<int> w;
        for(auto &[sign,f]:character(I,H)) {
            int top=0,boxes=0;
            vector<int> shifts{0};
            for(auto [m,t]:f) {
                top+=m*t;
                for(int j=1;j<=m;++j) {
                    period=lcm(period,j);
                    ++boxes;
                    for(int l=shifts.size()-1;l>=0;--l)
                        shifts.push_back(shifts[l]+t+j);
                }
            }
            assert(top%2==0);
            deg=max(deg,boxes-2);
            for(int j:shifts) w.push_back(top/2-j);
        }
        return w;
    }

    // Compute a whole row by the finite product, independently of its chambers.
    vector<long long> table(int I,int H) {
        maxn=max(maxn,I+i0+k); maxh=max(maxh,H);
        assert(I+i0+k<=5000 && H<=5000);
        Vec v;
        for(auto &[sign,f]:character(I,H)) {
            int top=0;
            for(auto [m,t]:f) top+=m*t;
            int L=top/2;
            Vec a(L+1);
            a[0]=1;
            for(auto [m,t]:f) for(int j=1;j<=m;++j) {
                for(int b=L;b>=t+j;--b) a[b]-=a[b-t-j];
                for(int b=j;b<=L;++b) a[b]+=a[b-j];
            }
            if((int)v.size()<=L) v.resize(L+1);
            for(int j=0;j<=L;++j) v[L-j]+=sign*(a[j]-(j?a[j-1]:0));
        }
        vector<long long> out;
        for(Z x:v) {
            assert(-(Z(1)<<62)<x && x<(Z(1)<<62));
            out.push_back((long long)x);
        }
        return out;
    }

    Z sample(Ray p,bool delta) {
        auto &v=cache[{p.x,p.y}];
        if(v.empty()) v=table(p.x,p.y);
        maxu=max(maxu,p.z);
        auto get=[&](int j)->Z {return j>=0 && j<(int)v.size()?v[j]:0;};
        return get(p.z)-(delta?get(p.z-1):0);
    }

    bool forward(Ray b,Cone v,int mask,bool delta,int depth=0) {
        Z f[6][6][6];
        const int dx=mask&1?deg:0,dy=mask&2?deg:0,dz=mask&4?deg:0;
        for(int x=0;x<=dx;++x) for(int y=0;y<=min(dy,deg-x);++y)
          for(int z=0;z<=min(dz,deg-x-y);++z)
            f[x][y][z]=sample(b+period*(x*v[0]+y*v[1]+z*v[2]),delta);
        for(int a=1;a<=dx;++a) for(int x=dx;x>=a;--x)
          for(int y=0;y<=min(dy,deg-x);++y) for(int z=0;z<=min(dz,deg-x-y);++z)
            f[x][y][z]-=f[x-1][y][z];
        for(int a=1;a<=dy;++a) for(int x=0;x<=dx;++x)
          for(int y=min(dy,deg-x);y>=a;--y) for(int z=0;z<=min(dz,deg-x-y);++z)
            f[x][y][z]-=f[x][y-1][z];
        for(int a=1;a<=dz;++a) for(int x=0;x<=dx;++x)
          for(int y=0;y<=min(dy,deg-x);++y) for(int z=min(dz,deg-x-y);z>=a;--z)
            f[x][y][z]-=f[x][y][z-1];
        for(int x=0;x<=dx;++x) for(int y=0;y<=min(dy,deg-x);++y)
          for(int z=0;z<=min(dz,deg-x-y);++z) if(f[x][y][z]<0) {
            if(x+y+z && depth<5) {
                int j=x?0:y?1:2;
                return forward(b,v,mask^(1<<j),delta,depth+1) &&
                       forward(b+period*v[j],v,mask,delta,depth+1);
            }
            cerr<<"failed "<<P<<" "<<k<<" i "<<b.x+i0<<" H "<<b.y<<" u "<<b.z
                <<" delta "<<delta<<" mask "<<mask<<" orders "<<x<<","<<y<<","<<z<<"\n";
            for(Ray s:v) cerr<<s.x<<","<<s.y<<","<<s.z<<" ";
            cerr<<"\n";
            return false;
        }
        if(delta) ++growth; else ++progressions;
        return true;
    }

    void certify(Cone v) {
        ++cones;
        int low[3]={};
        for(Form f:walls) {
            int side=0;
            for(int j=0;j<3;++j) {
                int a=value(f,v[j]);
                if(a==0) continue;
                assert(side==0 || a*side>0);
                side=a;
                if(a>0 && f.t<0) low[j]=max(low[j],(-f.t+a-1)/a);
                if(a<0 && f.t>=0) low[j]=max(low[j],1+f.t/(-a));
            }
        }
        for(int x=0;x<low[0]+period;++x)
         for(int y=0;y<low[1]+period;++y)
          for(int z=0;z<low[2]+period;++z) {
            Ray b=x*v[0]+y*v[1]+z*v[2];
            int mask=(x>=low[0])+2*(y>=low[1])+4*(z>=low[2]);
            int i=b.x+i0;
            if(!forward(b,v,mask,false)) abort();
            if(b.z>=1 && ((b.y>=i && b.z<=i+2) ||
               (P && b.y>=i-1 && b.z<=i)))
                if(!forward(b,v,mask,true)) abort();
          }
    }

    void sweep(Ray p,Ray q) {
        assert(p.x*q.y-p.y*q.x==1);
        set<Pair> cuts;
        for(auto l:lines) cuts.insert({dot(l,p),dot(l,q)});
        int last=cuts.begin()->second;
        for(auto [u,v]:cuts) {
            if(v<last) {
                sweep(p,p+q);
                sweep(p+q,q);
                return;
            }
            last=v;
        }
        cache.clear();
        auto it=cuts.find({0,0});
        for(;;) {
            p.z=it->first;
            q.z=it->second;
            if(++it==cuts.end()) break;
            while(p.z<it->first) {
                Ray r=p; ++r.z;
                certify({p,r,q});
                p=r;
            }
            while(q.z<it->second) {
                Ray r=q; ++r.z;
                certify({p,q,r});
                q=r;
            }
        }
        certify({p,q,Ray{0,0,1}});
    }

    void run() {
        auto a=cuts(1,0),b=cuts(0,1),c=cuts(0,0);
        for(int l=0;l<(int)c.size();++l) {
            for(int shift=0;shift<=1;++shift)
                walls.push_back({a[l]-c[l],b[l]-c[l],-1,c[l]+shift});
        }
        walls.insert(walls.end(),{{0,0,1,-1},{-1,1,0,-i0},{-1,1,0,1-i0},
                                  {1,0,-1,i0+2},{1,0,-1,i0}});
        for(auto f:walls) if(f.c==-1 && (f.a>0 || f.b>0)) lines.insert({f.a,f.b});
        lines.insert({0,0});
        assert(deg<=5);
        sweep({1,0},{1,1});
        sweep({1,1},{0,1});
        cout<<(P?"P":"C")<<k<<" degree "<<deg<<" period "<<period<<" cones "
            <<cones<<" character "<<progressions<<" increasing "<<growth
            <<" maxima "<<maxn<<" "<<maxh<<" "<<maxu<<endl;
    }
    Check(bool p,int j):P(p),k(j),i0(5-j) {}
};
int main() {
    Check(false,2).run();
    Check(false,3).run();
    Check(true,3).run();
    Check(true,4).run();
}
