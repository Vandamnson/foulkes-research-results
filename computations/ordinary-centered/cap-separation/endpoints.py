"""Small outer degrees, alternate counts, and polarization constants over the rationals."""
from fractions import Fraction
from itertools import permutations
from math import comb, prod, factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'critical-kernel'))
from small import direct, burnside, traces, weight, partitions

def four():
    sites=((1,2),(2,3),(3,-1),(-6,-4))
    assert all(sum(row)==0 for row in zip(*sites))
    co=[1]
    for x,y in sites:
        co=[x*a+y*b for a,b in zip(co+[0],[0]+co)]
    print('coefficients',*co)
    assert co==[-36,-138,-142,-8,24]
    for d in (0,2,3):
        ans=[]
        for i in range(d+1):
            # Average multilinear values over all orders of the four positions.
            u=sum(prod(a for a,b in z[i:])*x**(d-i)*prod(a*y-b*x for a,b in z[:i])
                  for z in permutations(sites)
                  for x,y in (sites if d else ((1,0),)))
            val=Fraction(u,factorial(4))
            formula=sum(Fraction((-1)**h*comb(i,h)*co[h],comb(4,h))
                        *sum(x**(d-i+h)*y**(i-h) for x,y in sites) for h in range(i+1)) if d else co[0]
            assert formula==val!=0
            ans.append(val)
        print('d',d,'values',*ans)

def triple(p):
    u=((1,0),(1,1),(1,-1))
    c=(2,-1,-1)
    # Average over the two distinct slots that enter the determinant.
    acc=0
    for j,(x,y) in enumerate(u):
        v=list(u[:j]+u[j+1:])+[(1,0)]*(p-3)
        acc+=c[j]*sum((a*y-b*x)*(h*y-k*x)
                      for i,(a,b) in enumerate(v) for r,(h,k) in enumerate(v) if i<r)
    assert Fraction(acc,comb(p-1,2))==-Fraction(2,comb(p-1,2))-2*(1+Fraction(2,p-1))

def finite():
    print('a tails legal equal strict skipped')
    for a in range(2,7):
        seen=total=flat=skip=0
        for d in range(a+1,3*a-1):
            for m in range(a+1,d+1):
                for tail in partitions(d-m,m,a-2):
                    seen+=1
                    assert a*m-d>=m
                    for b in range(a+1,m+1):
                        if a*b-d<m:
                            skip+=1
                            continue
                        lam=(a*b-d,m)+tail
                        left=direct(a,b,lam)
                        right=direct(b,a,lam)
                        assert 0<=left<=right,(a,b,lam,left,right)
                        total+=1
                        flat+=left==right
            weight.cache_clear()
            burnside.cache_clear()
            traces.cache_clear()
        print(a,seen,total,flat,total-flat,skip,flush=True)

if __name__=='__main__':
    four()
    for p in range(7,101):triple(p)
    print('triple test for p from 7 to 100')
    finite()
