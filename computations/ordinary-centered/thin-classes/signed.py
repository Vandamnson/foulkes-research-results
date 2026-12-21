"""Two upper letters. Expand the signed lower alphabet before the cycle traces."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"absolute-rows"))
from coefficients import full
from classes import class_size, parts


@cache
def choices(ls,ks):
    # Coefficients for the second letter in a product of binary characters.
    w=Counter({0:1})
    for l,k in zip(ls,ks):
        a=Counter()
        for t,c in w.items():
            for i in range(k+1):
                a[t+i*l]+=c
        w=a
    return w


@cache
def strips(beta):
    # Terms of the two dual Pieri removals. Record only the second
    # upper exponent. The first is then forced by total degree.
    tab=Counter()
    for mask in product((0,1),repeat=4):
        u,v,r,s=mask
        a,b=beta[0]-u,beta[1]-v
        i,j=a-r,b-s
        if a>=b>=0 and i>=j>=0:
            tab[i,j,r+s]+=(-1)**sum(mask)
    return tab


def raw(n,d):
    data=Counter()
    neg=ties=0
    for ls in parts(n,n):
        count=class_size(ls)
        for ks in product(range(d+1),repeat=len(ls)):
            size=sum(l*k for l,k in zip(ls,ks))
            if size>n*d//2:
                continue
            lower=choices(ls,ks)
            upper=choices(ls,tuple(d-k for k in ks))
            # Jacobi-Trudi for two lower parts. On the tensor product
            # of two symmetric powers, only constant splittings per cycle
            # contribute to the trace of the permutation on the fixed weight.
            for j in range(size//2+1):
                trace=lower[j]-lower[j-1]
                if not trace:
                    continue
                neg+=trace<0
                ties+=len(ls)<n
                for t,c in upper.items():
                    data[size-j,j,t]+=c*trace*count
    assert all(x>=0 and x%factorial(n)==0 for x in data.values())
    return data,neg,ties


def check():
    total=positive=moved=neg=low=equal=0
    for n in range(3,9):
        for d in range(2,8):
            if n*d>25:
                continue
            tab,z,f=raw(n,d)
            moved+=f
            neg+=z
            for w,expected in full(n,d).items():
                A,B,u,v=w+(0,)*(4-len(w))
                num=sum(c*(tab[i,j,B+t]-tab[i,j,B+t-1])
                        for (i,j,t),c in strips((u,v)).items())
                assert Q(num,factorial(n))==expected,(n,d,w,num,expected)
                total+=1
                positive+=expected>0
                low+=expected>0 and u>0
                equal+=expected>0 and A==B
    print("Two-upper-row multiplicities, positive, positive lower tail, positive upper tie",
          total,positive,low,equal)
    print("Nonzero trace terms on moved cycles, negative terms",moved,neg)


if __name__=="__main__":
    check()
