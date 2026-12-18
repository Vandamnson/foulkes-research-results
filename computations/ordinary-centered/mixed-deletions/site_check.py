"""An exact site specialization above the square-root scale. No floating-point determinants."""
from pathlib import Path
from math import comb,factorial,log,prod
from fractions import Fraction as Q
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'short-suffix'))
from dual import dual,parts

def bareiss(a):
    n=len(a)
    last=sgn=1
    for j in range(n-1):
        if not a[j][j]:
            i=next((i for i in range(j+1,n) if a[i][j]),None)
            if i is None:return 0
            sgn=-sgn
            a[i],a[j]=a[j],a[i]
        p=a[j][j]
        for i in range(j+1,n):
            for k in range(j+1,n):
                a[i][k],r=divmod(p*a[i][k]-a[i][j]*a[j][k],last)
                assert r==0
        last=p
    return a[-1][-1]*sgn if n else 1

def specialize(nu,M,centers):
    # Alphabet with M letters 1, then subtract the alphabet M/c_j.
    n=len(nu)
    maxh=max(nu,default=0)+n
    h=[1]
    for k in range(1,maxh+1):
        h.append(h[k-1]*(M+k-1)//k)
    for c in centers:
        assert not M%c
        for k in range(maxh,0,-1):
            h[k]-=M//c*h[k-1]
    return bareiss([[h[v-i+j] if v-i+j>=0 else 0 for j in range(n)]
                    for i,v in enumerate(nu)])

def coefficient(nu,M):
    n=len(nu)
    p=sum(nu)
    beta=[x+n-i-1 for i,x in enumerate(nu)]
    D=Q(prod(x-y for i,x in enumerate(beta) for y in beta[i+1:]),
        prod(factorial(i) for i in beta))
    raw=specialize(nu,M,())
    assert raw==D*prod(M+j-i for i,x in enumerate(nu) for j in range(x))
    return raw,Q(raw,M**p)/D

if __name__=='__main__':
    total=0
    for p in range(10):
        for v in parts(p):
            b,c=coefficient(v,32)
            assert b>0
            # Equal roots at M cancel whole letters exactly.
            assert specialize(v,32,(32,32,32))==specialize(v,29,())
            total+=1
    print(total,'checks of the content product and three repeated inverse roots')
    print('M U p s p^2/M log(site scalar) joint/(site*cross)')
    for k in range(2,5):
        U=2**(3*k)
        M=2**(4*k)
        v=(U//2,U//2,U//4)+(2,)*(2**(k+1))
        centers=(U,U,2*U)
        raw,j=coefficient(v,M)
        ratio=Q(specialize(v,M,centers),raw)/dual(v,centers)
        assert ratio>0
        print(M,U,sum(v),len(v),format(sum(v)**2/M,'.4f'),
              format(log(j.numerator)-log(j.denominator),'.5f'),
              format(float(ratio),'.7f'))

