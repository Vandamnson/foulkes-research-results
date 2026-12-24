"""Exact center inequalities using shifted first powers, with two marked colors."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import factorial
assert __debug__


def check():
    stats=Counter()
    for F,w,b,c in product((1,2,4,6),(Q(1,3),Q(5,2)),(0,1),(0,1)):
        # Work at fixed maximum, with bit b preferred.
        x,x3,p,q=Q(3,5),Q(1,23),Q(2,3),Q(3,8)
        t=Q(1,19)
        y=1/t if b else t
        z=w/y**b
        # Only the maximum site can have weight exceeding one. It must be exterior then.
        if (b+c)%2==0 and w>=1:
            continue
        L=Counter()
        M=H=U=Q(0)
        for bit,i,j in product(range(2),range(5),range(5)):
            f=F-bit+j-i
            marked=bool(i+j)
            sym=(c+bit)%2==0
            r=z*y**bit*p**i*q**j/(factorial(i)*factorial(j))
            for v in range(f+2):
                for a in range(f+2-v):
                    u=r*x**v*x3**a
                    for l in (-1,0,1):
                        if v+a<=f+l:
                            L[l]+=u
                    if v+a>f:
                        continue
                    occ=u if marked else u/(1+(-1 if sym else 1)*u)
                    M+=a*occ
                    H+=bit*occ
                    U+=occ
                    if a or bit!=b:
                        if not marked:
                            assert u<=w*(x3 if a else t)
                        stats["weak hit sites"]+=1
        assert M<=x3*L[-1]/((1-w*x3)*(1-x3))
        if b:
            assert U-H<=L[1]/(y*(1-w*t))
            stats["missing count inequalities"]+=1
        else:
            assert H<=L[-1]*y/(1-w*t)
            stats["height inequalities"]+=1
        stats["later exponent inequalities"]+=1
        stats["changed if inverse shift used"]+=b and (U-H>L[-1]/(y*(1-w*t)))
        stats["large exterior maximum"]+=w>1
    for k,v in stats.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    check()
