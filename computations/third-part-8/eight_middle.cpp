// Finite middle ranks, centered t-weights indexed by minus half the exponent.
#include <array>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#include <cstdlib>
#ifdef NDEBUG
#error Assertions required
#endif
using namespace std;
using Int=__int128;
struct Term{int j,v,k,c;};
array<array<vector<Term>,9>,4> rows;
using Poly=vector<Int>;

void mulbin(Poly &p,int j){
    assert(j>0);
    for(int h=0;h+j<int(p.size());h++)p[h]-=p[h+j];
}
void divbin(Poly &p,int j){
    for(int h=int(p.size())-1;h>=j;h--)p[h-j]+=p[h];
}
int main(int argc,char **argv){
    assert(argc==1);
    int r,i,j,v,k,c;
    while(cin>>r>>i>>j>>v>>k>>c){
        assert((r==1||r==3)&&0<=i&&i<=8);
        assert(abs(j)<=6&&abs(v)<=5&&abs(k)<=80&&abs(c)<=10000);
        rows[r][i].push_back({j,v,k,c});
    }
    assert(cin.eof());
    for(int r:{1,3})for(i=0;i<=8;i++){
        assert(!rows[r][i].empty());
        long long mass=0;
        for(auto t:rows[r][i])mass+=abs(t.c);
        assert(mass<=10000);
    }
    cout<<"a pairs failed_pairs failed_weights minimum_active_margin\n";
    long long total=0,labs=0,bad=0;
    for(int a=13;a<=54;a++){
        int count=0,fail=0,hits=0;
        long long lowest=1000000000;
        for(int d=23;d<=12*a-13;d+=2){
            const int w=2*a+d-8;
            const int H=3*a+2*d+40;
            assert(H<1500);
            Poly z(H+1);
            for(auto t:rows[d%4][4]){
                int e=t.j*a+t.v*d+t.k;
                assert(e%2==0 && -e/2<=H);
                if(e<=0)z[-e/2]+=t.c;
            }
            for(int l=1;l<=6;l++)divbin(z,l);
            for(i=0;i<=8;i++)if(i!=4){
                int e=abs(i-4);
                // Coefficient indices b correspond to the shift -(2b+1).
                Poly V(H+1);
                for(auto t:rows[d%4][i]){
                    int len=t.j*a+t.v*d+t.k;
                    assert(t.j==2 && len%2!=0 && (-len-1)/2<=H);
                    if(len<0)V[(-len-1)/2]+=t.c;
                }
                if(e==1||e==2)for(int l=1;l<=4-e;l++)divbin(V,l);
                if(i<1||i>3){
                    for(auto c:V)assert(!c);
                    continue;
                }
                Poly charge(H+1);
                const int mid=e*(w-e)/2;
                for(int b=0;b<=H;b++)if(V[b]){
                    assert(i>=1&&i<=3 && V[b]>0 && b+mid<=H);
                    charge[mid+b]+=V[b];
                    if(mid-b-1>=0)charge[mid-b-1]-=V[b];
                }
                for(int l=0;l<e;l++)mulbin(charge,w-l);
                for(int l=1;l<=e;l++)divbin(charge,l);
                for(int h=0;h<=H;h++){
                    assert(charge[h]>=0);
                    z[h]-=charge[h];
                }
            }
            bool ok=true;
            for(int h=0;h<=H;h++){
                Int margin=z[h]-(h<=a+d+6?a+d+60:0);
                assert(-1000000000000000000LL<margin && margin<1000000000000000000LL);
                if(h<=a+d+6)lowest=min(lowest,(long long)margin);
                if(margin<0){
                    if(ok&&bad<50)cerr<<a<<" "<<d<<" "<<h<<" "<<(long long)margin<<"\n";
                    ok=false;
                    hits++;
                }
            }
            ++count; ++total;
            labs+=H+1;
            if(!ok)++fail,++bad;
        }
        cout<<a<<" "<<count<<" "<<fail<<" "<<hits<<" "<<lowest<<"\n";
    }
    cout<<"total "<<total<<" labels "<<labs<<" failed pairs "<<bad<<"\n";
    return bad!=0;
}
