"""Test the alternating constituents, determinant multiplication and complementary shape."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from math import comb,prod
from tableau_check import lr,plus,parts
from batch_check import chi,classes,sorted_type


@cache
def coeffs(n,k,inner,outer):
    # Cycle-index recursion p_r[h_k] or p_r[e_k], then h_n or e_n.
    if not n:return {():Q(1)}
    out=defaultdict(Q)
    for r in range(1,n+1):
        for mu,z in classes(k):
            sign=(-1)**((r-1)*outer+(k-len(mu))*inner)
            v=tuple(r*x for x in mu)
            for tail,c in coeffs(n-r,k,inner,outer).items():
                out[sorted_type(v+tail)]+=Q(sign,z*n)*c
    return {t:c for t,c in out.items() if c}


def multiplicity(pol,nu):
    value=sum(c*chi(nu,rho) for rho,c in pol.items())
    assert value.denominator==1 and value>=0
    return value


def transpose(nu):
    return tuple(sum(x>=j for x in nu) for j in range(1,nu[0]+1))


def checks():
    determinant=positive=rectangles=equal=0
    for k,n in [(2,2),(2,3),(2,4),(2,5),(2,6),(4,2),(4,3),(4,4)]:
        alt=coeffs(n,k,0,1)
        involution=coeffs(n,k,1,1)
        sym=coeffs(n,k+1,0,0)
        for theta in parts(k*n):
            v=multiplicity(alt,theta)
            assert v==multiplicity(involution,transpose(theta))
            equal+=1
            if len(theta)>n:
                assert not v
                continue
            label=plus(theta,(1,)*n)
            assert v==multiplicity(sym,label)
            determinant+=1
            if v:
                positive+=1
                for r in range(len(theta),n+1):
                    R=theta[0]+3
                    beta=tuple(R-1-j for j in reversed(theta+(0,)*(r-len(theta))))
                    psi=(R,)*r+(1,)*(n-r)
                    assert min(beta)>=2 and lr(psi,label)[beta]==1
                    rectangles+=1
    print('transpose',equal,'determinant',determinant,'nonzero',positive,
          'rectangles',rectangles)


def moments():
    count=0
    for k in (2,4,6):
        for d in range(k+2,21):
            for exterior in (False,True):
                J=comb(d,k) if exterior else comb(d+k-1,k)
                # For each exponent r of the first coordinate, list its multiplicity.
                weights=([comb(d-1,k),comb(d-1,k-1)] if exterior else
                      [comb(d+k-i-2,k-i) for i in range(k+1)])
                assert sum(weights)==J
                s=sum((2**i)*v for i,v in enumerate(weights))
                assert Q(s,J)<=1+Q(k*2**k,d)
                m=min(12,J)
                a=[1]+[0]*m
                for i,j in enumerate(weights):
                    a=[sum(a[h-t]*comb(j,t)*(2**(t*i)) for t in range(min(h,j)+1))
                       for h in range(m+1)]
                for n in range(1,m+1):
                    assert Q(a[n],comb(J,n))<=Q(s**n,prod(range(J-n+1,J+1)))
                    count+=1
    print('tilted sampling comparisons',count)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    checks()
    moments()

