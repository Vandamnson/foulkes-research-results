"""Nested restrictions of mixed raw and lifted tests, including nonzero initial shifts."""
from itertools import combinations
from math import prod
from random import Random
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'several-free-slots'))
from splitting import split,invlow,mult,basis,averaged,evalform
assert __debug__


def run(a,chain,g,f,width,seed):
    rng=Random(seed)
    def vec():
        return tuple(rng.randint(1,4) for _ in range(width))
    def form(deg):
        return {i:rng.randint(-4,6) for i in basis(deg,width)}
    def lift(R,B,j):
        I=invlow(B,j)
        return {u:Q(evalform(R,mult(I,{u:1},j)),B[()]**(j+1)) for u in basis(j,width)}
    def restrict(P,B,j):
        return {u:evalform(P,mult(B,{u:1})) for u in basis(j,width)}
    def project(P,B,j):
        L=lift(restrict(P,B,j),B,j)
        return {u:P.get(u,0)-L.get(u,0) for u in set(P)|set(L)}
    def eq(P,R):
        return all(P.get(i,0)==R.get(i,0) for i in set(P)|set(R))
    def rows(A,k):
        return [tuple(evalform(P,v) for v in powers[:k])+(evalform(P,allpts),) for P in A]
    v=[vec() for i in range(a)]
    powers=[split([u]*a) for u in v]
    allpts=split(v)
    original=split(v[chain[0]:])
    counts=[0]*4
    d=chain[0]*(chain[0]+1)
    weights=[d+i for i in range(a-chain[0])]
    shift=1
    for p,j in zip(chain,chain[1:]):
        q=max(0,f-1)
        r=g-q
        W=split(v[p:])
        T=split(v[j:p])
        B=mult(W,T)
        Y=T[()]
        X=W[()]
        Phi=prod(t[0]**c for t,c in zip(v[p:],weights))
        assert B==split(v[j:])
        for k in range(4):
            R=form(j)
            L=lift(R,B,j)
            assert eq(lift(lift(R,T,j),W,p),L)
            allreturned=split(v[j:chain[0]])
            R0=lift(R,allreturned,j)
            assert eq(lift(R0,original,chain[0]),L)
            counts[0]+=1
        fixed=lift({():1},W,p)
        new=lift({():1},B,j)
        assert all(e==Y*t for e,t in zip(rows([fixed],j)[0],rows([new],j)[0]))
        # shift and K are small formal powers in the local polynomial checks.
        K=1
        Delta=f-q
        s0=shift+K
        s1=s0+Delta
        assert a-s1>=p
        outside=[form(a-s0) for i in range(p-j)]
        by=prod(evalform(F,powers[j+i]) for i,F in enumerate(outside))
        assert all(len(key)<=a-s0 for P in outside for key in P)
        for c in range(j+1):
            raw=[form(a-s1) for _ in range(c)]
            free=[lift(form(p),W,p) for _ in range(j+q-c)]
            before=rows(raw+free+[fixed]*r,j)
            after=rows(raw+free+[new]*r,j)
            # Keep the quotient of each assigned exterior test at its old point.
            assert int(by)%Y**s0==0
            value=Phi*X**K*Y**d*by*averaged(before,j)
            expected=Phi*X**K*Y**(s0+d+r)*(by//Y**s0)*averaged(after,j)
            assert value==expected and Q(value).denominator==1
            counts[1]+=1
            for h in range(j+1):
                prescribed=(raw+free)[:h]
                Qh=[project(P,B,j) for P in prescribed]
                R=[form(p) for _ in range(q+j-h)]
                G=[lift(F,W,p) for F in R]
                PS=[project(P,B,j) for P in G]
                RH=[lift(restrict(F,T,j),B,j) for F in R]
                assert all(eq(P,lift(project(F,T,j),W,p)) for F,P in zip(R,PS))
                assert all(e[-1]==0 for e in rows(Qh+PS,j))
                val=averaged(rows(Qh+G+[fixed]*r,j),j)
                check=0
                for i in range(j-h+1):
                    for A in combinations(range(len(R)),i):
                        sub=[PS[k] if k in A else RH[k] for k in range(len(R))]
                        term=Y**r*averaged(rows(Qh+sub+[new]*r,j),j)
                        assert Q(Phi*X**K*Y**d*term).denominator==1
                        check+=term
                        counts[2]+=1
                assert check==val
        # The new exterior points precede the previously returned ones.
        weights=[s0+d+r]*(p-j)+[e+K for e in weights]
        shift=s1
        f=q
        counts[3]+=1
    return counts


if __name__=="__main__":
    totals=[0]*4
    for args in [(9,(3,2,1),3,3,3),(12,(4,3,1),5,3,3),(13,(5,3,2,1),4,4,3),
                 (16,(6,4,3,2,1),4,3,2),(14,(5,4,2,1),6,1,2)]:
        cases=[run(*args,i) for i in range(3)]
        s=list(map(sum,zip(*cases)))
        print("a chain g f width",*args,"composition pairs assignments grouped terms returns",*s,flush=True)
        totals=[x+y for x,y in zip(totals,s)]
    print("totals",*totals)
