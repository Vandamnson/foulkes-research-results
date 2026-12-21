"""Power sums, inverse moments and the full two-letter alternant, over Q."""
from collections import Counter
from fractions import Fraction as Q
from math import factorial, perm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"absolute-rows"))
from coefficients import full
from classes import parts, character, class_size


def merge(c,d):
    return tuple(sorted(c+d,reverse=True))


def series(n,d,cap):
    # Outer series via Newton recursion on the Adams powers.
    data=[Counter({(0,()):Q(1)})]
    for l in range(1,n+1):
        layer=Counter()
        for t in range(1,l+1):
            for (b,c),coef in data[l-t].items():
                for j in range(min(d,(cap-sum(c))//t)+1):
                    for rho in parts(j,j):
                        idx=merge(c,tuple(x*t for x in rho))
                        v=coef*Q(class_size(rho),l*factorial(j))
                        for r in range(d-j+1):
                            layer[b+r*t,idx]+=v
        data.append(layer)
    # Two exponential cross factors, with the singles marked as y later.
    for h in (0,1):
        layer=Counter()
        for (b,c),coef in data[-1].items():
            for j in range(cap-sum(c)+1):
                for rho in parts(j,j):
                    v=coef*Q((-1)**len(rho)*class_size(rho),factorial(j))
                    layer[b-h*j,merge(c,rho)]+=v
        data[-1]=layer
    return data[-1]


def run():
    tests=ties=positive=terms=nontrivial=changed=0
    for n in range(3,8):
        for d in range(2,8):
            if n*d>25:
                continue
            ref=full(n,d)
            tab=series(n,d,7)
            for shape,value in ref.items():
                if len(shape)<3:
                    continue
                A,B,*tail=shape
                m=sum(tail)
                if m>7:
                    continue
                f=character(tuple(tail),(1,)*m)
                total=direct=without=Q(0)
                for rho in parts(m,m):
                    t=sum(r for r in rho if r>1)
                    mult=character(tuple(tail),rho)
                    marked=Q(perm(m,t)*mult,f)
                    moment=Q(factorial(m-t),factorial(m))
                    num=tab[B,rho]-tab[B-1,rho]
                    total+=f*marked*moment*num
                    direct+=mult*num
                    without+=f*marked*num/m**t
                    terms+=num!=0
                    nontrivial+=t>0 and num*mult!=0
                assert direct==total==value,(shape,total,value)
                changed+=without!=total
                tests+=1
                ties+=A==B
                positive+=total>0
    assert changed>0 and positive>0 and ties>0
    print("Nonempty tails through size seven, positive, tied upper lengths",tests,positive,ties)
    print("Nonzero power-sum terms, contributing nonsingletons",terms,nontrivial)
    print("Answers changed by freezing the inverse moment at 1/m",changed)


if __name__=="__main__":
    run()
