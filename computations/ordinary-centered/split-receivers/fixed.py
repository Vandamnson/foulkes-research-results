"""Enumerate assignments with labeled fixed tests and verify the projected equations."""
from itertools import permutations,combinations
from fractions import Fraction as Q
from math import prod
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"several-free-slots"))
from splitting import split,invlow,mult,evalform,basis,averaged
assert __debug__


def run(a,m,p,q,r,h,seed):
    rng=Random(seed)
    def vec():
        return tuple(rng.randint(1,5) for i in range(h))
    def form(n):
        return {i:rng.randint(-5,6) for i in basis(n,h)}
    def restrict(B,A,p):
        return {i:evalform(B,mult(A,{i:1})) for i in basis(p,h)}
    def lift(R,A,p):
        inv=invlow(A,p)
        return {i:Q(evalform(R,mult(inv,{i:1},p)),A[()]**(p+1)) for i in basis(p,h)}
    def proj(P):
        D=lift(restrict(P,A,p),A,p)
        return {i:P.get(i,0)-D.get(i,0) for i in set(P)|set(D)}
    def row(B,k):
        return tuple(evalform(B,Z) for Z in marks[:k])+(evalform(B,L),)
    v=[vec() for i in range(a-m)]
    z=[vec() for i in range(m)]
    U=split(v)
    T=split(z[p:])
    A=mult(U,T)
    L=mult(A,split(z[:p]))
    marks=[split([t]*a) for t in z]
    X=U[()]
    Y=T[()]
    C=m*(m+1)
    fixed=lift({():1},U,m)
    short=lift({():1},A,p)
    assert row(fixed,p)==tuple(Y*w for w in row(short,p))
    g=q+r
    o=m-p
    outside=[form(a) for i in range(o)]
    total=lost=swaps=groups=0
    for n in range(p+1):
        raw=[form(a) for i in range(n)]
        free=[lift(form(m),U,m) for i in range(p+q-n)]
        B=outside+raw+free+[fixed]*r
        R=[row(D,m) for D in B]
        old=0
        default=0
        for choices in permutations(range(m+g),m):
            val=prod(R[i][j] for j,i in enumerate(choices))*prod(R[i][-1] for i in range(m+g) if i not in choices)
            old+=val
            total+=1
            zfixed=sum(i>=m+q for i in choices)
            swaps+=bool(zfixed)
            assert r-zfixed>=max(0,r-m)
            if any(i not in choices for i in range(o)):
                assert sum(i>=o for i in choices)>=p+1
                lost+=1
            if choices[p:]==tuple(range(o)):
                default+=val
        assert old==averaged(R,m)
        assert default==prod(R[i][p+i] for i in range(o))*Y**r*averaged(
            [row(D,p) for D in raw+free+[short]*r],p)
        for j in range(p+1):
            protect=[proj(D) for D in (raw+free)[:j]]
            L0=[form(m) for i in range(q+p-j)]
            B0=[lift(D,U,m) for D in L0]
            rows=[row(P,p) for P in protect]
            assert all(w[-1]==0 for w in rows)
            allsum=averaged(rows+[row(D,p) for D in B0]+[row(fixed,p)]*r,p)
            Q0=[row(proj(D),p) for D in B0]
            H0=[row(lift(restrict(R,T,p),A,p),p) for R in L0]
            assert all(w[-1]==0 for w in Q0)
            assert all(tuple(x+y for x,y in zip(l,k))==row(B1,p) for l,k,B1 in zip(Q0,H0,B0))
            acc=0
            for l in range(p-j+1):
                for subset in combinations(range(q+p-j),l):
                    active=[Q0[i] if i in subset else H0[i] for i in range(q+p-j)]
                    term=Y**r*averaged(rows+active+[row(short,p)]*r,p)
                    assert (term*(X*Y)**C).denominator==1
                    acc+=term
                    groups+=1
            assert acc==allsum
    return total,lost,swaps,groups


if __name__=="__main__":
    totals=[0]*4
    for args in [(5,2,1,0,3,3),(7,3,2,1,2,3),(7,3,1,2,1,4),
                 (8,4,2,2,3,2),(9,5,3,2,1,3),(9,5,4,1,2,2)]:
        rows=[run(*args,seed) for seed in (2,8,17,36)]
        vals=list(map(sum,zip(*rows)))
        totals=[x+y for x,y in zip(totals,vals)]
        print("a m p q r letters",*args,"assignments exterior losses fixed swaps groups",*vals,flush=True)
    print("totals",*totals)
