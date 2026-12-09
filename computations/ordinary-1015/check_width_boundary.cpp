// Adjacent ordinary Foulkes for a fixed second row m at (m-1,m).
// Tables are the S_n-invariant multiplicities in Schur functors of Std_n.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

using Count = unsigned __int128;
using Mask = uint32_t;
using Table = std::vector<Count>;

static std::string decimal(Count x) {
    std::string s;
    do { s.push_back('0'+int(x%10)); x/=10; } while (x);
    std::reverse(s.begin(),s.end());
    return s;
}

class Boundary {
    int m, rows, sites;
    Mask limit;
    std::vector<Mask> shapes;
    std::vector<int> rank;
    std::vector<uint64_t> factorial;
    std::vector<Table> totals;
    int outer=0, cap=0;

    bool need(int n) const { return outer ? n==outer : n>=2 && (m%2 || n>=m-1); }

    // On a single particle, shear sends e_i to e_i+sign*e_(i+step).
    // On a wedge, reordering the moved particle supplies the other sign.
    void shear(Table& values, int i, int step, bool subtract) const {
        const int j=i+step;
        const Mask low=(Mask(1)<<i)-1;
        const Mask middle=((Mask(1)<<(j-i-1))-1)<<i;
        const Mask hole=(Mask(1)<<i) | (Mask(1)<<j);
        const Mask end=Mask(1)<<(sites-2);
        for (Mask v=(Mask(1)<<(rows-1))-1; v<end; ) {
            const Mask packed=v & middle;
            const Mask source=(v & low) | (packed<<1)
                              | ((v & ~(low|middle))<<2) | (Mask(1)<<i);
            const int from=rank[source], to=rank[source^hole];
            if (subtract != bool(std::popcount(packed)%2)) values[to]-=values[from];
            else values[to]+=values[from];
            const Mask bit=v & -v, advance=v+bit;
            v=advance | (((advance^v)>>2)/bit);
        }
    }

    // A length-c permutation cycle contributes (1-z^c)^(-1) to the
    // generating function of complete symmetric functions of its eigenvalues.
    void add_cycle(Table& values, int c) const {
        for (int i=0;i+c<sites;++i) shear(values,i,c,false);
    }

    // Jacobi's complementary-minor identity. Starting with the unbounded
    // cycle operator, remove every term in which more than cap holes move.
    // A stationary hole can be passed only by a moving hole within c sites.
    void remove_terms(Table& child, Count value, Mask holes, Mask rest,
                      Mask optional, int remaining, int c) const {
        const Mask moving=holes^rest, landed=moving>>c;
        if (!(rest&landed)) {
            int inversions=std::popcount(moving)*(c+1);
            for (Mask bits=rest;bits;bits&=bits-1) {
                const int h=std::countr_zero(bits);
                inversions+=std::popcount((moving>>h)&((Mask(1)<<c)-1));
            }
            const int destination=rank[(limit-1)^(rest|landed)];
            if (inversions%2) child[destination]+=value;
            else child[destination]-=value;
        }
        if (!remaining) return;
        while (optional) {
            const Mask next=optional & -optional;
            optional-=next;
            remove_terms(child,value,holes,rest|next,optional,remaining-1,c);
        }
    }

    void truncate_cycle(Table& child,const Table& input,int c) const {
        const Mask bottom=(Mask(1)<<c)-1;
        for (size_t i=0;i<shapes.size();++i) {
            if (!input[i]) continue;
            const Mask holes=(limit-1)^shapes[i], required=holes&bottom;
            const int remaining=m-cap-1-std::popcount(required);
            if (remaining>=0)
                remove_terms(child,input[i],holes,required,holes^required,remaining,c);
        }
    }

    void trace_classes(const Table& values, int n, int last, int repeats,
                       uint64_t centralizer) {
        if (need(n)) {
            const uint64_t size=factorial[n]/centralizer;
            for (size_t i=0;i<values.size();++i) totals[n][i]+=size*values[i];
        }
        const int stop=outer ? outer : m;
        for (int c=std::max(1,last);c<=stop-n;++c) {
            const int next=n+c;
            if (!need(next) && next+c>stop) continue;
            const int frequency=(c==last ? repeats+1 : 1);
            auto child=values;
            add_cycle(child,c);
            if (outer && cap<m) truncate_cycle(child,values,c);
            trace_classes(child,next,c,frequency,centralizer*c*frequency);
        }
    }

    void build() {
        for (int n=1;n<=m;++n) if (need(n)) totals[n].assign(shapes.size(),0);
        Table vacuum(shapes.size());
        vacuum[0]=1;
        for (int i=sites-2;i>=0;--i) shear(vacuum,i,1,true);
        trace_classes(vacuum,0,0,0,1);
    }

public:
    explicit Boundary(int width,int tail_rows=0):m(width),rows(tail_rows ? tail_rows : m-2),sites(rows+m),
        limit(Mask(1)<<sites),rank(limit,-1),factorial(m+1,1),totals(m+1) {
        for (Mask mask=0;mask<limit;++mask) {
            if (std::popcount(mask)==rows) {
                rank[mask]=int(shapes.size());
                shapes.push_back(mask);
            }
        }
        for (int n=1;n<=m;++n) {
            factorial[n]=factorial[n-1]*n;
        }
    }

    void run() {
        build();
        for (int n=2;n<=m;++n) if (need(n)) {
            for (Count& x:totals[n]) {
                if (x%factorial[n]) std::abort();
                x/=factorial[n];
            }
        }
        uint64_t checked=0, equal=0, failures=0, checksum=0;
        Count maxgap=0;
        for (size_t i=0;i<shapes.size();++i) {
            Mask reduced=shapes[i];
            if (!(reduced & (limit>>1))) continue;
            const Count source=totals[m-1][i];
            Count target=totals[m][i];
            for (int j=1;reduced & (limit>>1);++j) {
                // Delete a full top row; pad the remaining partition with zero.
                reduced=((reduced^(limit>>1))<<1)|1;
                const Count correction=totals[m-j][rank[reduced]];
                if (j%2) target-=correction; else target+=correction;
                if (m%2==0) break;
            }
            // The true target and source are nonnegative and <2^127.
            // Wrapped target signals a bug in the character calculation.
            if (target>>127) std::abort();
            ++checked;
            equal+=(target==source);
            failures+=(target<source);
            if (target>=source) maxgap=std::max(maxgap,target-source);
            checksum=checksum*1000003+uint64_t(source)*17+uint64_t(target);
            if ((i%30013==0 || checked<=5) && checked<400000)
                std::cout<<"sample "<<shapes[i]<<' '<<decimal(source)<<' '<<decimal(target)<<'\n';
        }
        std::cout<<"a "<<m-1<<" b "<<m<<" width "<<m<<" rows "<<rows+1
                 <<" total "<<checked<<" strict "<<checked-equal-failures
                 <<" equal "<<equal<<" violations "<<failures
                 <<" largest_gap "<<decimal(maxgap)<<" checksum "<<checksum<<'\n';
        if (failures) std::exit(1);
    }

    void direct(int a,int b) {
        outer=a; cap=b; build();
        Table source=std::move(totals[a]);
        outer=b; cap=a; build();
        const Table& target=totals[b];
        uint64_t checked=0,equal=0,failures=0,checksum=0;
        uint64_t edge_checked=0,edge_equal=0,edge_hash=0;
        for (size_t i=0;i<shapes.size();++i) {
            const Mask mask=shapes[i];
            int size=-rows*(rows-1)/2;
            for (Mask v=mask;v;v&=v-1) size+=std::countr_zero(v);
            const int width=std::bit_width(mask)-rows;
            if (a*b-size<width) continue;
            if (source[i]%factorial[a] || target[i]%factorial[b]) std::abort();
            const Count s=source[i]/factorial[a], t=target[i]/factorial[b];
            ++checked;
            equal+=s==t;
            if (t<s) {
                ++failures;
                std::cout<<"violation "<<a<<' '<<b<<" mask "<<mask
                         <<" source "<<decimal(s)<<" target "<<decimal(t)<<'\n';
            }
            checksum=checksum*1000003+uint64_t(s)*17+uint64_t(t);
            if (width==m) {
                ++edge_checked; edge_equal+=s==t;
                edge_hash=edge_hash*1000003+uint64_t(s)*17+uint64_t(t);
            }
        }
        std::cout<<"a "<<a<<" b "<<b<<" width_at_most "<<m<<" total "<<checked
                 <<" equal "<<equal<<" violations "<<failures<<" checksum "<<checksum
                 <<" boundary "<<edge_checked<<" boundary_equal "<<edge_equal
                 <<" boundary_checksum "<<edge_hash<<'\n';
        if (failures) std::exit(1);
    }
};

int main(int argc,char** argv) {
    if (argc==4) {
        const int a=std::atoi(argv[1]), b=std::atoi(argv[2]), w=std::atoi(argv[3]);
        if (a<3 || a>=b || b>w || w>13) return 2;
        Boundary(w,a-1).direct(a,b);
        return 0;
    }
    const int m=argc==2 ? std::atoi(argv[1]):0;
    // This range bounds the invariant class sums below 2^128.
    if (m<4 || m>13) return 2;
    Boundary(m).run();
}
