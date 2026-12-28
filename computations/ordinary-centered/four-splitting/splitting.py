"""Weyl extraction of actual plethysms and inversion of both series."""
from collections import Counter
from functools import cache
from math import comb
import sys
sys.path.insert(0, "../neighboring-tails")
from characters import accumulate, clean, ordinary, involution
from partner import direct, weights
from cluster import add, mul, hw, wedge, G


def trial(u,v,w,f,max_n):
    nu=(4,)*u+(3,)*v+(2,)*w+(1,)*f
    m=len(nu)
    L=m+2
    p=sum(nu)
    N=2*u+w+4
    even=v+f==0
    end=min(p,max_n)
    assert L<=end
    # Upper bound on dimensions for packing nonnegative coefficients.
    bound=comb(comb(end+4+m,end+3)+end-1,end)
    involution.BITS=bound.bit_length()+5
    involution.B=1<<involution.BITS

    @cache
    def K(n,c):
        if n<L or c<2:return ()
        if n*c<p+8:return ()
        a=clean(involution.direct(n,c,nu))
        if p<=8 and n<=6 and c<=6:
            assert a==clean(ordinary(n,c,nu))
        return a

    @cache
    def P(s,c):
        return accumulate((mul(wedge(c,j),K(s-j,c)),(-1)**j)
                          for j in range(min(c+1,s-L)+1))

    @cache
    def M(s,g):
        v0=accumulate((mul(wedge(s,j),P(s,g-j)),(-1)**j)
                      for j in range(min(g-2,s+1)+1))
        if even and s==N-1 and 4<=g<=s+3:
            v0=clean(add(v0,wedge(s,g-2),(-1)**(g-1)))
        assert all(x>=0 for x in hw(v0).values()),(nu,s,g,hw(v0))
        assert g<=s+1 or not v0,(nu,s,g,hw(v0))
        return v0

    total=checks=late=0
    for s in range(L,end+1):
        for g in range(2,s+4):
            value=M(s,g)
            total+=sum(value)
            checks+=1
        assert M(s,2)==((1,) if even and s==N else ())
        if f==0 and u-w in (1,3) and s==L+(u-w+1)//2:
            assert Counter(dict(weights(M(s,s-1))))==direct((u-w-1)//2,w,v)
        top=(f==0 and (s-L,u-w) in ((0,1),(1,3)))
        assert M(s,s+1)==(G(v,1) if top else ()), (nu,s,hw(M(s,s+1)))
        late+=sum(M(s,s+1))
        if s<end:
            diff=add(K(s+1,s),K(s,s+1),-1)
            assert min(hw(diff).values(),default=0)>=0
    print((u,v,w,f),"sites",L,end,"checks",checks,"generators",total,
          "late",late,"correction",int(even and end>=N-1))
    involution.partial.cache_clear()
    involution.coeff.cache_clear()


if __name__=="__main__":
    for args in ((2,0,0,0,8),(2,0,0,1,8),(2,1,0,0,8),
                 (2,0,1,0,9),(2,1,1,0,8),(2,1,0,1,8),
                 (2,0,1,1,8),(2,1,1,1,8),(3,0,0,0,10),
                 (3,1,0,0,8),(3,0,1,0,10),(3,0,2,0,9),
                 (4,0,1,0,8),(4,1,1,0,9)):
        trial(*args)
