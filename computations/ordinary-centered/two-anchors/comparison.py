"""Check both sides of (3), (6) against ordinary multiplicities on small instances."""
from spaces import *

def main():
    stats=Counter()
    strict=None
    for a in range(3,11):
        K=24
        tails=[nu for p in range(0,9) for nu in parts(p,min(4,a-2)) if max(nu,default=0)<=a]
        if a>=7:
            tails.extend([(2,)*h for h in range(5,min(a-2,7)+1)])
        for nu in tails:
            for m in range(a,min(22,(a*(a+1)-sum(nu))//2)+1):
                mu=(m,)+nu
                i0=centered(a,mu)
                i1=centered(a+1,mu)
                D=i1-i0
                L=cap(a,m,nu)
                S=mult(a,a+1,m,nu)
                T=mult(a+1,a,m,nu)
                assert 0<=S<=i0 and 0<=i1-T<=L and T>=S and D>=0
                stats['adjacent pairs of multiplicities']+=1
                stats['actual cap losses']+=int(i1>T)
                stats['overcounts by L']+=int(L>i1-T)
                stats['negative D minus L']+=int(L>D)
                stats['positive sources']+=int(S>0)
                old=None
                for H in range(5):
                    U,V=bounds(a,m,nu,H,K)
                    assert 0<=V<=D and L<=U and T-S>=D-L>=V-U
                    assert old is None or old==U
                    old=U
                    stats['bounds by H']+=1
                    stats['nonzero V']+=int(V>0)
                    stats['V greater than U']+=int(V>U)
                    stats['V less than U']+=int(V<U)
                    if V>U and S and L and strict is None:
                        strict=(a,m,nu,H,S,T,D,L,V,U)
                if a<=7 and m<=a+3 and sum(nu)<=6:
                    for gap in (2,3):
                        s=mult(a,a+gap,m,nu)
                        t=mult(a+gap,a,m,nu)
                        assert s<=i0 and t>=T and t>=s and t-s>=D-L
                        stats['larger gap pairs of multiplicities']+=1
    for k,v in sorted(stats.items()):print(k,v)
    print('Sample with V>U, L>0, S>0 (a,m,nu,H,S,T,D,L,V,U)',strict)

if __name__=='__main__':main()

