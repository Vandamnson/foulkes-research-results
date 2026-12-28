"""Test the free remainder and the relation correction by ordinary extraction."""
from functools import cache
from math import comb
import sys
sys.path.insert(0,"../rank-compensation")
from edge import direct,weights
sys.path.insert(0,"../neighboring-tails")
from characters import involution,accumulate,clean
from cluster import G,wedge,hw,mul,add

def bracket(a):
    return ((1 if a>=0 else -1),)*abs(a)

def check(v,f):
    nu=(4,)+(3,)*v+(1,)*f
    m=len(nu)
    M=v+3
    L=m+2
    t=m
    beta=f-v-2
    end=min(10,sum(nu))
    bound=comb(comb(end+3+m,end+2)+end,end+1)
    involution.BITS=bound.bit_length()+5
    involution.B=1<<involution.BITS

    @cache
    def K(n,c):
        if n<L or n*c<sum(nu)+8:return ()
        return clean(involution.direct(n,c,nu))

    stats=[0,0,0,0]
    for s in range(L,end+1):
        J=s-M
        rho=s-m-1
        if J==1:continue
        b=rho*J-2*v-3

        @cache
        def P(c):
            q=accumulate((mul(wedge(c,j),K(s-j,c)),(-1)**j)
                         for j in range(min(s-L,c+1)+1))
            if t<J<=c:
                z=mul(G(J,c-J),G(1,M*c+beta-J))
                stats[1]+=int(bool(z))
                q=clean(add(q,z,(-1)**(J-t)))
            assert min(hw(q).values(),default=0)>=0
            return q

        @cache
        def remainder(c):
            p=P(c)
            if J>t:return p
            z=accumulate((mul(mul(bracket(b-(rho-h)*(J+1) if h<rho else max(0,b)),
                                      wedge(M-1,h)),G(s,c-s+h)),(-1)**(rho-h))
                         for h in range(rho+1))
            assert min(hw(z).values(),default=0)>=0
            return clean(add(p,z,-1))

        stats[0]+=1
        for g in range(3,s+3):
            u=accumulate((mul(wedge(s,j),remainder(g-j)),(-1)**j)
                          for j in range(min(g-3,s+1)+1))
            assert min(hw(u).values(),default=0)>=0,(v,f,s,g,hw(u))
            assert not u or g<=s
            stats[2]+=sum(u)
            if g==s-1:
                if rho==1 and b<0:u=clean(add(u,mul(bracket(-b),G(M-1,1))))
                assert dict(weights(u))==direct(1,v,0,f,rho-1),(v,f,s,hw(u))
                stats[3]+=sum(u)
        for c in range(max(3,s),s+2):
            z=add(mul(P(c),G(c,c-s+1)),mul(P(c+1),G(c+1,c-s)),-1)
            if (s,c)!=(5,6):assert min(hw(z).values(),default=0)>=0
    print("v f",v,f,"sites corrections free dimensions Euler twist-one dimensions",*stats)
    involution.partial.cache_clear()
    involution.coeff.cache_clear()

if __name__=="__main__":
    for v,f in ((0,1),(0,2),(0,3),(0,4),(1,1),(1,2),(1,3),
                (2,1),(2,2),(2,3),(3,1),(3,2),(4,1)):
        check(v,f)
