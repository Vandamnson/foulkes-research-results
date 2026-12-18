"""Check the Fourier multiplier by HCIZ Taylor series independent of Schur branching."""
from pathlib import Path
from math import factorial as fact,prod
from fractions import Fraction as Q
from collections import Counter
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'balanced-flags'))
from check import pts,dim,branch
assert __debug__
L=8


def det(A):
    if len(A)==1: return A[0][0]
    return sum((-1)**i*c*det([r[:i]+r[i+1:] for r in A[1:]])
               for i,c in enumerate(A[0]) if c)


@cache
def complete(x):
    h=[1]+[0]*L
    for t in x:
        for i in range(1,L+1):
            h[i]+=t*h[i-1]
    return h


@cache
def schur(x,lam):
    if not lam: return 1
    h=complete(x)
    return det([[h[v+j-i] if v+j>=i else 0 for j in range(len(lam))]
                for i,v in enumerate(lam)])


@cache
def terms(R,t,k):
    for_list=[]
    for m in pts(k,k,len(t)):
        c=schur(t,tuple(z for z in m if z))
        if c:
            f=prod(Q(fact(R-i-1),fact(R-i-1+v)) for i,v in enumerate(m))
            for_list.append((tuple(v for v in m if v),c*f))
    return for_list


@cache
def orbit(x,t):
    # Cauchy-Binet expansion of the exponential determinant divided
    # by both Vandermondes, including zero test coordinates implicitly.
    R=len(x)
    a=tuple(Q(2*z+R-2*i-1,2) for i,z in enumerate(x))
    return tuple(sum((c*schur(a,m) for m,c in terms(R,t,k)),Q())
                 for k in range(L+1))


def mul(a,b):
    return tuple(sum(a[i]*b[k-i] for i in range(k+1)) for k in range(L+1))


@cache
def multiplier(t,extra):
    u=(1,)+(0,)*L
    for z in t:
        # Real moment generating function, so sinc becomes sinhc.
        f=tuple(Q(z**k,2**k*fact(k+1)) if k%2==0 else Q() for k in range(L+1))
        for _ in range(extra):
            u=mul(u,f)
    return u


@cache
def paths(x,r):
    if len(x)==r:
        return Counter({x:1})
    u=Counter()
    for y in branch(x):
        u.update(paths(y,r))
    return u


def main():
    labels=checks=mixtures=0
    for R in range(3,8):
        for N in range(0,9):
            for x in pts(N,N,R):
                if x[-1]: continue
                labels+=1
                for t in [(1,),(-2,3),(1,1),(-1,1,3)]:
                    r=len(t)
                    if r>=R: continue
                    a=paths(x,r)
                    assert sum(dim(y)*cnt for y,cnt in a.items())==dim(x)
                    mix=[Q()]*(L+1)
                    for y,cnt in a.items():
                        q=Q(cnt*dim(y),dim(x))
                        for h,c in enumerate(orbit(y,t)):
                            mix[h]+=q*c
                    assert mul(mix,multiplier(t,R-r))==orbit(x,t),(x,t)
                    checks+=1
                    mixtures+=len(a)
    print('Orbital Fourier identity:',labels,'labels,',checks,'test spectra,',
          checks*(L+1),'rational coefficients through order',L)
    print('Components in the ordinary restriction mixtures:',mixtures)


if __name__=='__main__':
    main()

