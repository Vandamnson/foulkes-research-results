// Exact full-rank witnesses for the bracket coefficient assertion.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

using namespace std;
static constexpr int P=10007;
using Vec=vector<int>;
using Triple=array<int,3>;
static uint32_t state=432117;
static uint32_t step() { return state=1664525U*state+1013904223U; }
static int inverse(int a) {
    assert(a>0 && a<P);
    int x=1;
    for(int n=P-2;n;n/=2) {
        if(n&1) x=x*a%P;
        a=a*a%P;
    }
    return x;
}
static int dimension(const Vec& d,int p) {
    Vec a={1};
    for(int h:d) {
        Vec b(a.size()+h);
        for(int i=0;i<(int)a.size();i++)
            for(int j=0;j<=h;j++) b[i+j]+=a[i];
        a.swap(b);
    }
    assert((int)a.size()==2*p+1);
    return a[p]-a[p-1];
}
static bool add(vector<Vec>& piv,Vec& v) {
    for(int i=0;i<(int)v.size();i++) if(v[i]) {
        if(piv[i].empty()) {
            int r=inverse(v[i]);
            for(auto &x:v) x=x*r%P;
            piv[i]=v;
            return true;
        }
        int c=P-v[i];
        for(int j=i;j<(int)v.size();j++) v[j]=(v[j]+c*piv[i][j])%P;
    }
    return false;
}

// At each sample use columns (mark, t, 1). For an edge, place
// the mark in each allowed position, keeping the Laplace sign.
struct Evaluation {
    int p,n,m;
    vector<Vec> dif;
    vector<Triple> G;
    vector<Vec> partial;
    Vec v;
    Evaluation(int count,int labels,int samples):
        p(count),n(labels),m(samples),dif(n*n,Vec(m)),G(p),
        partial(p+1,Vec(m,1)),v(m) {
        for(int j=0;j<m;j++) {
            Vec t(n);
            for(auto &x:t) x=step()%P;
            for(int a=0;a<n;a++) for(int b=0;b<n;b++)
                dif[a*n+b][j]=(P+t[a]-t[b])%P;
        }
    }
    void walk(int k,int taken) {
        if(k==p) {
            assert(taken==(1<<p)-1);
            for(int i=0;i<m;i++) v[i]=(v[i]+partial[k][i])%P;
            return;
        }
        for(int j=0;j<3;j++) {
            int x=G[k][j];
            if(x>=p || (taken&(1<<x))) continue;
            // A cyclic reordering accounts for the sign.
            const Vec& z=dif[G[k][(j+1)%3]*n+G[k][(j+2)%3]];
            for(int i=0;i<m;i++) partial[k+1][i]=partial[k][i]*z[i]%P;
            walk(k+1,taken|(1<<x));
        }
    }
    void generate(const Vec& d) {
        // Start with a valid list of triples from the sorted degrees.
        // Random swaps that retain three distinct entries give further
        // witnesses. Only achieved rank is used.
        int pos=0;
        for(int i=0;i<n;i++)
            for(int j=0;j<d[i]+int(i<p);j++,pos++)
                G[pos%p][pos/p]=i;
        assert(pos==3*p);
        for(int s=0;s<16*p;s++) {
            int a=(step()>>8)%p,b=(step()>>8)%p;
            int i=step()%3,j=step()%3;
            if(a==b) continue;
            if(find(G[a].begin(),G[a].end(),G[b][j])!=G[a].end()) continue;
            if(find(G[b].begin(),G[b].end(),G[a][i])!=G[b].end()) continue;
            swap(G[a][i],G[b][j]);
        }
        Vec check(n);
        for(auto e:G) {
            assert(e[0]!=e[1] && e[0]!=e[2] && e[1]!=e[2]);
            for(int x:e) check[x]++;
        }
        for(int i=0;i<n;i++) assert(check[i]==d[i]+int(i<p));
        fill(v.begin(),v.end(),0);
        walk(0,0);
        for(auto& x:v) x%=P;
    }
};

static int cases=0,total=0;
static void check(int p,Vec d) {
    const int r=dimension(d,p);
    int m=r+6;
    assert(r>0 && p<=12 && 2*(P-1)<2147483647);
    Evaluation A(p,d.size(),m);
    vector<Vec> piv(m);
    int col=0,rank=0;
    while(rank<r && col<80*r+200) {
        A.generate(d);
        rank+=add(piv,A.v);
        col++;
    }
    cout<<p<<" degrees ";
    for(int i=0;i<p;i++) cout<<d[i];
    cout<<" extra "<<(d.size()-p)<<" columns "<<col
        <<" dimension "<<r<<" rank "<<rank<<endl;
    assert(rank==r);
    cases++;
    total+=rank;
}
static void list_degrees(int p,int left,int cap,int low,Vec& d) {
    int n=p-(int)d.size();
    if(n==0) {
        if(!left && (p!=12 || (d[0]>=7 && count(d.begin(),d.end(),0)<4)) && (p!=6 || count(d.begin(),d.end(),1)<=2)) check(p,d);
        return;
    }
    for(int j=min(cap,left-(n-1)*low);j>=max(low,(left+n-1)/n);j--) {
        d.push_back(j);
        list_degrees(p,left-j,j,low,d);
        d.pop_back();
    }
}
int main() {
    for(int i=2;i*i<=P;i++) assert(P%i);
    for(int p:{6,8,10,12}) {
        Vec d;
        list_degrees(p,2*p,p-2,p==6?1:0,d);
        if(p==12) continue;
        d.assign(p-1,2);
        d.push_back(1);
        d.push_back(1);
        check(p,d);
    }
    check(4,{1,1,1,1,1,1,1,1});
    check(6,{3,3,3,1,1,0,1});
    cout<<"certified cases "<<cases<<" total pivots "<<total<<endl;
}
