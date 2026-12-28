"""Test (2) and (3) by ordinary Weyl extraction, inversion and Adams operations."""
from functools import cache
from itertools import permutations, combinations, product
from math import comb, prod
import sys
sys.path.insert(0,"../neighboring-tails")
from characters import clean, accumulate, mul, wedge, involution


def choose(n,j):
    if j<0:return 0
    return comb(n,j) if n>=0 else (-1)**j*comb(j-1-n,j)


def check(nu,end):
    p=sum(nu)
    m=len(nu)
    L=m+2
    mu=tuple(sum(i>=j for i in nu) for j in range(1,5))
    assert L<=end<=p
    cont=sum(j-i for i,r in enumerate(nu) for j in range(r))
    # Evaluate the dual Jacobi-Trudi determinant at n ones,
    # adding an alphabet with complete series H(X^i) marked by y.
    @cache
    def evaluation(n,i):
        ans=[0]*5
        for perm in permutations(range(4)):
            sign=(-1)**sum(a>b for a,b in combinations(perm,2))
            parts=tuple(a-j+b for j,(a,b) in enumerate(zip(mu,perm)))
            if min(parts)<0:continue
            if i==0:
                for j,d in enumerate(parts):
                    ans[0]+=sign*sum((-1)**(r-1)*r*choose(n,d-r)
                                      for r in range(1,d+1))*prod(
                            choose(n,b) for k,b in enumerate(parts) if k!=j)
            else:
                # elementary series (1+t)^n (1-(-t)^i y)
                for eps in product((0,1),repeat=4):
                    r=sum(eps)
                    ans[r]+=sign*(-1)**((i+1)*r)*prod(
                               choose(n,d-i*a) for d,a in zip(parts,eps))
        return ans

    for n in range(-2,end+4):
        assert evaluation(n,0)[0]*n*(n*n-1)==evaluation(n,1)[0]*(
                    p*n*n+2*n*cont-p*p)
    def measure(q,i,r):
        return sum((-1)**(q-a)*comb(q,a)*evaluation(a-2,i)[r]
                   for a in range(q+1))
    bound=comb(comb(end+2+m,end+1)+end,end+1)
    involution.BITS=bound.bit_length()+5
    involution.B=1<<involution.BITS

    @cache
    def K(n,c):
        return clean(involution.direct(n,c,nu)) if n>=L and n*c>=p+8 else ()

    @cache
    def P(s,c):
        if c==2:
            if all(i%2==0 for i in nu) and s in (p//2+3,p//2+4):
                return (1,) if s==p//2+4 else (-1,)
            return ()
        return accumulate((mul(wedge(c,i),K(s-i,c)),(-1)**i)
                          for i in range(min(c+1,s-L)+1))
    tot=[0]*4
    for s in range(L,end+1):
        R=T=V=M=0
        for g in range(2,s+3):
            pol=accumulate((mul(wedge(s,i),P(s,g-i)),(-1)**i)
                           for i in range(min(s+1,g-2)+1))
            assert g<=s+1 or not pol
            t=s-g
            R+=sum(pol)
            T+=t*sum(pol)
            V+=t*t*sum(pol)
            M+=3*sum((len(pol)-1-2*j)**2*v for j,v in enumerate(pol))
        assert R==measure(s,1,0)
        def bracket(i,b=0):
            return sum((r-1)**b*measure(s-i,i,r) for r in range(1,5))
        assert 2*T==(s-1)*(R+bracket(2))-2*bracket(1,1)
        assert M+3*s*V==(3*s*((s-1)*T+bracket(1,2)-(s-1)*bracket(2,1))
                       +4*comb(s,3)*(bracket(3)-R)-6*measure(s,0,0))
        tot=[x+y for x,y in zip(tot,[R,T,V,M])]
    print(nu,L,end,*tot)
    involution.partial.cache_clear()
    involution.coeff.cache_clear()


if __name__=="__main__":
    print("tail first last sums of R T V M")
    for nu,end in (((4,4),8),((4,4,2),9),((4,4,4),10),((4,4,2,1),8),
                   ((4,4,3,3),9),((4,4,4,3,2,1),9),((4,4,4,4),9)):
        check(nu,end)
