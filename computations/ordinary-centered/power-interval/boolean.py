"""Check Small (5) before division on the right, in two group algebras."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import factorial, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"mixed-deletions"))
from operators_check import add, mul, types, subsets, times
assert __debug__


def op(n,B,C,series):
    def z(rho):
        return prod(k**s*factorial(s) for k,s in Counter(rho).items())
    return {times(x,y):z(a)*z(b)*series[a,b] for x,a in types(n,B)
            for y,b in types(n,C) if series.get((a,b))}


def exp(g,r,s):
    unit={((),()):Q(1)}
    f=unit
    term=unit
    for k in range(1,r+s+1):
        tmp=defaultdict(Q)
        for (a,b),x in term.items():
            for (u,v),y in g.items():
                if sum(a+u)<=r and sum(b+v)<=s:
                    tmp[tuple(sorted(a+u)),tuple(sorted(b+v))]+=x*y/k
        term=tmp
        f=add([(1,f),(1,term)])
    return {(a[::-1],b[::-1]):x for (a,b),x in f.items()}


def check(r,s,C,D):
    n=r+s
    A=frozenset(range(n))
    B=frozenset(range(r))
    U=list(subsets(A))
    R={((j,),()):-sum(Q(c)**(-j) for c in C)/j for j in range(1,r+1)}
    R.update({((),(j,)):-sum(Q(d)**(-j) for d in D)/j for j in range(1,s+1)})
    G={((1,),()):Q(1),((),(1,)):Q(1),((2,),()):Q(1,41),
       ((),(2,)):Q(-1,43),((1,1),()):Q(1,59),((),(1,1)):Q(-1,61),
       ((1,),(1,)):Q(-1,19),((2,),(1,)):Q(1,113),((1,),(2,)):Q(-1,127),
       ((2,),(2,)):Q(-1,733),((2,1),(1,)):Q(2,823)}

    def family(g):
        f=exp(g,r,s)
        return {S:op(n,S&B,S-B,f) for S in U}

    W=family(R)
    J=family(G)
    joint=family(add([(1,G),(1,R)]))[A]
    assert joint==add((1,mul(W[E],J[A-E])) for E in U)
    assert joint!=family(add([(1,R),(1,{k:v for k,v in G.items() if not all(k)})]))[A]
    terms=[]
    mixed=0
    for H in U:
        root=add((1,W[E]) for E in U if H<=E)
        P=add((1,W[E]) for E in U if H&B<=E<=B)
        N=add((1,W[E]) for E in U if H-B<=E<=A-B)
        assert root==mul(P,N)
        site=add(((-1)**(len(H)-len(L)),J[A-L]) for L in subsets(H))
        terms.append((1,mul(root,site)))
        mixed+=bool(H&B and H-B and terms[-1][1])
    assert mixed and add(terms)==joint and terms[0][1]!=joint
    assert mul(W[A-{0}],J[A-{1}])!=mul(J[A-{1}],W[A-{0}])
    print("r s",r,s,"centers",C,D,"subsets",len(U),
          "nonzero mixed differences",mixed,"joint coefficients",len(joint))


if __name__=="__main__":
    for pair in ((3,2),(3,3),(4,2)):
        for c,d in (((9,9),(11,)),((7,-12),(13,19)),((11,17),(14,14))):
            check(*pair,c,d)
