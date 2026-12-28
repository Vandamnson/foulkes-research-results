// Small parameters in the hook comparison.
#define HOOK_LIBRARY
#include "finite.cpp"

struct Small {
    std::uint64_t family[3]{},diff1=0,diff2=0,Ztests=0,fail=0;
};

template<int L> struct Pair {
    Half<L> F,P,Z;
    void fill(const Half<L>& T,const Half<L>& T0,int r,int D,int j) {
        F.update(T,D-j,r+D-j);
        P.update(T0,D-j,r+D-j-1);
        Z.update(P,j,r+D-j);
    }
};

template<int L>
void test(const Pair<L>& x,const Pair<L>& y,int r,int D,int mode,int u,int b,Small& s) {
    int N=r+D;
    int S=mode==2?std::min(D,r+b+1):std::min({D,r+u,r+D-u});
    if(N>95 && S>20)return;
    int k=mode==2?b+3:D-u+1;
    ++s.family[mode];
    int d=x.F.d;
    if(d<0 || d%2 || d!=x.P.d+D-1 || (b>=0 && (d<y.F.d || y.F.d%2)))std::abort();
    auto fail=[&](int h,int j) {
        ++s.fail;
        if(s.fail<=50)
            std::cout<<"exception "<<N<<" "<<r<<" "<<mode<<" "<<u<<" "<<b
                     <<" check "<<h<<" position "<<j<<std::endl;
    };
    if(y.Z.d>=0) {
        if(x.Z.d<y.Z.d || (x.Z.d-y.Z.d)%2)std::abort();
        for(int i=y.Z.d%2;i<=y.Z.d;i+=2) {
            ++s.Ztests;
            if(x.Z.mu(i).compare(y.Z.mu(i))<0)fail(0,i);
        }
    }
    Number<L> g,prev,older;
    for(int j=0;2*j<=d+2-r;++j) {
        if(j>=D) {
            int i=d-D+1-2*(j-D);
            g=g+x.P.mu(i)-y.P.mu(i);
        }
        Number<L> C=g+x.F.mu(d-2*j)-y.F.mu(d-2*j);
        ++s.diff2;
        if((C.word[L-1]>>63) || C.compare(older)<0)fail(2,j);
        if(r%2 && 2*j>=d+5-r-2*k) {
            ++s.diff1;
            if(C.compare(prev)<0)fail(1,j);
        }
        older=prev;
        prev=C;
    }
}

template<int L>
void small(int N,Small& s) {
    if((N<=95 ? (8*N+4)/5 : 9*21)+3>=64*L)std::abort();
    Half<L> X,T,H,J;
    X.one();
    for(int h=1;2*h<=N && (N<=95 || h<=20);++h) {
        H.update(X,N-h+1,h);
        std::swap(X,H);
        for(int r:{h,N-h}) {
            int D=N-r;
            if(D<3 || r<4 || D%2==0)continue;
            T=X;
            std::array<Pair<L>,3> low;
            Pair<L> top,zero;
            for(int j=0;2*j<=D+1 && (N<=95 || D<=20 || r+j<=21);++j) {
                if(j) {
                    H.update(T,D-j+1,j);
                    std::swap(T,H);
                }
                J.update(T,r,N);
                if(2*j<D) {
                    auto& row=low[j%3];
                    row.fill(T,J,r,D,j);
                    test(row,zero,r,D,0,j,-1,s);
                    if(j && 2*j<=D-3)test(row,low[(j-1)%3],r,D,1,j,j-1,s);
                }
                if(j>=2) {
                    int a=D-j,b=j-2;
                    top.fill(T,J,r,D,a);
                    if(2*a>D)test(top,zero,r,D,0,a,-1,s);
                    test(top,low[b%3],r,D,2,a,b,s);
                }
            }
            if(r==D)break;
        }
    }
}

int main() {
    Small s;
    for(int N=7;N<=502;++N) {
        if(N<38)small<1>(N,s);
        else if(N<78)small<2>(N,s);
        else if(N<=95)small<3>(N,s);
        else small<4>(N,s);
        if(N==95 || N%100==0 || N==502)
            std::cout<<"through "<<N<<" singles "<<s.family[0]<<" steps "<<s.family[1]
                     <<" reflections "<<s.family[2]<<" differences "<<s.diff2
                     <<" centers "<<s.diff1<<" Z "<<s.Ztests<<" exceptions "<<s.fail<<std::endl;
    }
    return s.fail==1 ? 0:1;
}
