"""Check the operator identities on divided generators, including endpoints."""
from itertools import product
from math import factorial,prod
from fractions import Fraction as Q
assert __debug__

def plus(a,b,c=1):
    return tuple(x+c*y for x,y in zip(a,b))

def unit(i):
    return tuple(int(i==j) for j in range(4))

def vec(a):
    return tuple(i for i in product(range(a+1),repeat=3) if sum(i)<=a)

def raise_one(m,i,j):
    if m is None or not m[j]:return None,0
    return plus(plus(m,unit(i)),unit(j),-1),m[i]+1

def shift(m,alpha):
    if m is None:return None
    z=plus(m,(sum(alpha),)+tuple(-t for t in alpha))
    return z if min(z)>=0 else None

def formal(m,v):
    return {} if not v or m is None else {m:v}

def check():
    c=d=0
    for f in range(1,9):
        for b in vec(f):
            m=(f-sum(b),)+b
            for t in vec(f):
                if not any(t):continue
                z=shift(m,t)
                if z:
                    # Substitution in the ordinary homogeneous monomial basis.
                    factor=Q(prod(map(factorial,m)),prod(map(factorial,z)))
                    ordinary=Q(1)
                    for j,r in enumerate(t,1):
                        ordinary*=prod(range(m[j]-r+1,m[j]+1))
                    ordinary/=prod(range(m[0]+1,z[0]+1))
                    assert ordinary==factor
                    d+=1
                for j in range(1,4):
                    for i in range(j):
                        x,k=raise_one(z,i,j)
                        y,l=raise_one(m,i,j)
                        y=shift(y,t)
                        if x is not None and y is not None:assert x==y
                        lhs=formal(x or y,(k if x else 0)-(l if y else 0))
                        if not i:
                            rhs=formal(shift(m,plus(t,unit(j)[1:])),sum(t))
                        elif t[i-1]:
                            u=plus(plus(t,unit(j)[1:]),unit(i)[1:],-1)
                            rhs=formal(shift(m,u),-t[i-1])
                        else:rhs={}
                        assert lhs==rhs,(f,b,t,i,j,lhs,rhs)
                        c+=1
    print('site degrees 1 to 8 in four letters, commutators',c,'Fischer ratios',d)
if __name__=='__main__':check()
