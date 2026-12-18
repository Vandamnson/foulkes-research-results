"""Exact Taylor identity at arbitrary mass, including a nonzero functional of mass 0."""
from fractions import Fraction as Q
from itertools import product
from math import factorial as fac,prod,comb
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'linear-tails'))
from moments import contents,part,laurent
assert __debug__


def ordinary(shape,M,T,c,mu):
    # Functional (c+1) delta_1 - delta_2 on each positive log letter.
    F=M+len(T)
    vals=[Q() for _ in range(M+3)]
    for j in range(F+1):
        a=comb(F,j)*(c+1)**(F-j)*(-1)**j
        P=(1,)*(F-j)+(2,)*j
        for k,t in laurent(shape,P,T).items():
            x=k-mu*(sum(P)-sum(T))
            for l in range(M+3): vals[l]+=a*t*x**l
    return vals


@cache
def simplex(v,T,c,mu):
    M=len(v)
    r=len(T)
    out=[Q() for _ in range(M+1)]
    # 0,1 index the two positive atoms. 2..r+1 mark the negative choices.
    for labels in product(range(r+2),repeat=M):
        u=sum(x>=2 for x in labels)
        a=c**r*Q(fac(M+r),fac(M)*fac(u+r))
        a*=(-c)**u*(c+1)**labels.count(0)*(-1)**labels.count(1)
        a*=prod(fac(labels.count(j)) for j in range(2,r+2))
        x=sum((k-mu)*b for k,b in zip(v,[(1,2,*T)[i] for i in labels]))
        for l in range(M+1): out[l]+=a*x**l
    return out


if __name__=='__main__':
    count=zero=high=nonzero=0
    for M in (1,2,3,4):
        for T in [(-1,),(-1,0)]:
            for c in [0,Q(-1,2),Q(2,3),3]:
                for m in range(6):
                    for shape in part(m,m):
                        if len(shape)>M+1: continue
                        mu=Q(m,M)
                        L=ordinary(shape,M,T,c,mu)
                        R=[Q() for _ in range(M+1)]
                        for v,d in contents(shape,M).items():
                            for j,x in enumerate(simplex(tuple(sorted(v)),T,c,mu)):
                                R[j]+=d*x
                        assert L[:M+1]==R
                        count+=M+1
                        if c==0:
                            zero+=M+1
                            assert not any(R)
                            high+=int(any(L[M+1:]))
                        else: nonzero+=sum(bool(x) for x in R)
    assert high>0 and nonzero>0
    print('Coefficient comparisons through rank:',count,'zero mass:',zero)
    print('Nonzero checked coefficients:',nonzero,'zero-mass series nonzero above rank:',high)
