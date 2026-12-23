"""Finite checks of the high-mode projection, exterior contraction and twists."""
from itertools import combinations
from math import comb
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'binary-incidence'))
from weights import cost
assert __debug__


def project():
    lifts = homotopies = 0
    for K in range(1,10):
        # Lift Y^i by subtracting its Taylor remainder at X up to K-1.
        # Each scalar at Y^j multiplies X^(i-j).
        for i in range(K,K+10):
            f = Counter({i:1})
            for l in range(K):
                for j in range(l+1):
                    f[j] -= comb(i,l)*comb(l,j)*(-1)**(l-j)
            assert {j:x for j,x in f.items() if j>=K}=={i:1}
            assert all(sum(c*comb(j,l) for j,c in f.items())==0 for l in range(K))
            lifts += 1
        for N in range(K,K+8):
            for t in range(N-K+1):
                for D in combinations(range(K,N),t):
                    for i in range(K,N):
                        first = int(i in D)
                        if first:
                            contraction = (-1)**D.index(i)
                            E = tuple(x for x in D if x!=i)
                            wedge = (-1)**sum(x<i for x in E)
                            assert tuple(sorted(E+(i,)))==D
                        else:
                            wedge = (-1)**sum(x<i for x in D)
                            E = tuple(sorted(D+(i,)))
                            contraction = (-1)**E.index(i)
                            assert tuple(x for x in E if x!=i)==D
                        assert wedge*contraction==1
                        homotopies += 1
    print("monic lifts",lifts,"exterior homotopy tests",homotopies)


def twists():
    tested = large = changed = neg = 0
    margin = None
    for L in range(7,32):
        for q in sorted({3,(L-1)//2}):
            p = (L-2)*q
            for K in range(2,(L+1)//2):
                Bmax = min(L*(L-2*q)//2,(L-K+2)**2-(L-2)-1)
                if K<=q:
                    assert 2*Bmax>=L*(L-2*q)-1
                for t in sorted({0,1,K//2,K-1}):
                    m = L+t
                    for w in (1-(L-3)+comb(t+1,2),q-2+t*K-comb(t+1,2)):
                        P = p+2*w
                        assert p+w<=L*q+t*K and P<=L*q+2*t*q+2*t*max(0,K-q)
                        assert m*L-P-K*L>0
                        for j in (0,3,L+1):
                            for y in range(K-1):
                                for i in sorted({m-y,m+j}):
                                    for u,k in ((0,i),(1,i+2)):
                                        # cost checks its old inequality using the ceiling
                                        # of (p+w)/m. We check the stronger actual bound below.
                                        v = cost(m,j,(p+w+m-1)//m,P,w,K,u,k,i,y)
                                        if v is None:
                                            continue
                                        line = m*(K-2)+y*(j+1)-P-K*j
                                        if line>=0:
                                            assert v>=2*(L-K+2)**2-2*(L-2)
                                        else:
                                            assert v>m*m-2*(p+w)
                                            neg += 1
                                        assert v>2*Bmax
                                        tested += 1
                                        large += K>q
                                        changed += P>m*q
                                        margin = min(margin,v-2*Bmax) if margin else v-2*Bmax
    print("weight tests",tested,"large orders",large,"larger twists",changed)
    print("negative line degree",neg,"minimum excess over twice B",margin)


if __name__=="__main__":
    project()
    twists()
