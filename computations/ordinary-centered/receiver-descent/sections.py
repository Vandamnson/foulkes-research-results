"""Projection, reassignment, two successive restrictions and the coefficient of the surviving assignments."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,permutations
from math import prod
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'several-free-slots'))
from splitting import mult,basis,split,evalform,averaged,invlow
assert __debug__


def trial(a,m,g,h,seed):
    rng=Random(seed)
    def point():
        return tuple(rng.randrange(1,5) for _ in range(h))
    def form(n,r=None):
        return {w:rng.randrange(-4,6) for w in basis(n if r is None else r,h)}
    def restriction(B,V,n):
        return {w:evalform(B,mult(V,{w:1})) for w in basis(n,h)}
    def lift(R,V,n):
        M=invlow(V,n)
        d=V[()]**(n+1)
        H={w:Q(evalform(R,mult(M,{w:1},n)),d) for w in basis(n,h)}
        assert restriction(H,V,n)=={w:R.get(w,0) for w in basis(n,h)}
        return H
    def project(B,V,n):
        H=lift(restriction(B,V,n),V,n)
        return {w:B.get(w,0)-H.get(w,0) for w in set(B)|set(H)}
    v=[point() for _ in range(a-m)]
    z=[point() for _ in range(m)]
    U=split(v)
    L=mult(U,split(z))
    power=[split([t]*a) for t in z]
    def row(B,p):
        return tuple(evalform(B,S) for S in power[:p])+(evalform(B,L),)
    proj=groups=perms=0
    for p in range(1,m):
        T=split(z[p:])
        M=mult(U,T)
        W=M[()]
        for i in range(5):
            R=form(p)
            H=lift(R,M,p)
            assert lift(lift(R,T,p),U,m)=={w:H.get(w,0) for w in basis(m,h)}
            G=form(m)
            B=lift(G,U,m)
            D=project(B,M,p)
            E=lift(project(G,T,p),U,m)
            assert all(D.get(w,0)==E.get(w,0) for w in set(D)|set(E))
            proj+=1
        # Check the sum with all outside tests assigned to old slots.
        A=[form(a,a-m) for _ in range(m-p)]
        for c in range(p+1):
            J=[form(a,a-m) for _ in range(c)]
            H=[lift(form(m),U,m) for _ in range(g+p-c)]
            rows=[row(B,m) for B in A+J+H]
            targets=Counter()
            for chosen in permutations(range(m+g),m):
                rem=set(range(m+g))-set(chosen)
                val=prod(rows[r][i] for i,r in enumerate(chosen))*prod(rows[r][-1] for r in rem)
                outside=tuple(chosen.index(i) if i in chosen else -1 for i in range(m-p))
                targets[outside]+=val
                if -1 in outside:
                    assert sum(i>=m-p for i in chosen)>=p+1
                perms+=1
            assert sum(targets.values())==averaged(rows,m)
            fixed=tuple(range(p,m))
            F=prod(evalform(B,P) for B,P in zip(A,power[p:]))
            assert targets[fixed]==F*averaged([row(B,p) for B in J+H],p)
            # Group by projected old tests. Keep raw and previously lifted
            # protected tests in the very same expansion.
            for j in range(p+1):
                fixed=[row(project(B,M,p),p) for B in (J+H)[:j]]
                # Reconstruct a new list of distinct unrestricted tests.
                P=[lift(form(m),U,m) for _ in range(g+p-j)]
                free=[row(B,p) for B in P]
                q=[row(project(B,M,p),p) for B in P]
                rest=[row(lift(restriction(B,M,p),M,p),p) for B in P]
                assert all(not V[-1] for V in fixed+q)
                tot=0
                for k in range(p-j+1):
                    for S in combinations(range(g+p-j),k):
                        value=averaged(fixed+[q[i] if i in S else rest[i] for i in range(len(P))],p)
                        assert (value*W**(m*(m+1))).denominator==1
                        tot+=value
                        groups+=1
                assert tot==averaged(fixed+free,p)
    return proj,groups,perms


if __name__=="__main__":
    for a,m,g,h in [(5,2,4,3),(6,3,2,3),(8,3,5,3),(8,4,3,2),(9,5,2,2)]:
        vals=[trial(a,m,g,h,seed) for seed in (10,20,30)]
        print("a m g letters",a,m,g,h,"compositions grouped terms assignments",
              *[sum(col) for col in zip(*vals)],flush=True)
