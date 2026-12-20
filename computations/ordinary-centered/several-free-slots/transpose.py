"""Exact binary transpose checks including the marked average and ordinary multipliers."""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations_with_replacement,combinations,product
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"alternating-recovery"))
from operators import rank
assert __debug__


def check(a,m,g,d,cap):
    # Each normalized slot has coordinates (1,z). A binary test of degree r
    # in the second letter acts by e_r on a product and binom(a,r) z^r on a power.
    h=a-m
    @cache
    def elem(R):
        if not R:
            return {(0,)*a:1}
        E=Counter()
        for I in combinations(range(a),R[-1]):
            for k,w in elem(R[:-1]).items():
                E[tuple(u+(i in I) for i,u in enumerate(k))]+=w
        return E
    rows=defaultdict(list)
    extra=defaultdict(list)
    marks=defaultdict(set)
    for B in combinations_with_replacement(range(a+1),m+g):
        if sum(B)>cap:
            continue
        c=sum(x>0 for x in B)
        T=Counter()
        for I in combinations(range(m+g),m):
            P=tuple(B[i] for i in I)
            R=tuple(r for i,r in enumerate(B) if i not in I)
            f=1
            for x in P:
                f*=comb(a,x)
            for U,w in elem(R).items():
                key=tuple(sorted(u+p for u,p in zip(U,P)))+U[m:]
                T[key]+=w*f
        rmax=max(d-g,d-c if c<=m else 0)
        for offset in product(range(min(cap-sum(B),rmax)+1),repeat=h):
            s=sum(B)+sum(offset)
            if s>cap:
                continue
            Z={U[:m]+tuple(u+j for u,j in zip(U[m:],offset)):w for U,w in T.items()}
            assert all(sum(y)==s and max(y[:m])<=a+g and max(y[m:])<=d for y in Z)
            if max(offset)<=d-g:
                rows[s].append(Z)
            else:
                extra[s].append(Z)
    # The claimed marked extraction gives additional individual monomial rows.
    D=m*(m+1)
    if D<=min(a,d):
        for P in combinations_with_replacement(range(a-D+1),m):
            if sum(P)>cap:
                continue
            for V in product(range(min(cap-sum(P),d-D)+1),repeat=h):
                if sum(P+V)<=cap:
                    marks[sum(P+V)].add(P+V)
    n=f=e=t=0
    for s in range(cap+1):
        r=rank(rows[s])
        raw=rows[s]+extra[s]
        n+=len(rows[s]); e+=len(extra[s]); f+=r; t+=len(marks[s])
        assert rank(raw+[{key:1} for key in marks[s]])==r, (a,m,g,d,s)
    print("a m g d cap",a,m,g,d,cap,"raw rank normalized-extra extraction",n,f,e,t,flush=True)


if __name__=="__main__":
    for args in [(3,2,3,11,12),(3,2,5,13,14),(4,2,4,14,13),
                 (4,3,4,20,19),(6,2,3,26,4),(7,2,4,32,3)]:
        check(*args)
