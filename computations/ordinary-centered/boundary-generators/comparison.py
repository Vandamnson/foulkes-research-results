"""Reconstruct occupied characters from ordinary Weyl extraction and remove the relations."""
import sys
from functools import cache
from math import comb
from collections import Counter
sys.path.insert(0,'../shared-row')
from transfer import total,bracket,hw,G,mul,wedge,clean
from coefficients import tail, last
sys.path.insert(0,"../root-contraction")
sys.path.insert(0,"../neighboring-tails")
import involution
from neighbors import site,times

def weights(a):return Counter({len(a)-1-2*i:x for i,x in enumerate(a) if x})

def trial(v,f):
    M=v+1
    m=v+f
    L=m+2
    p=m+2*v
    nu=(3,)*v+(1,)*f
    bound=comb(comb(p+2+m,p+1)+p,p+1)
    involution.BITS=bound.bit_length()+1
    involution.B=1<<involution.BITS
    @cache
    def K(n,c):
        if n<L or c<2:return ()
        return clean(involution.direct(n,c,nu))

    def extra(s,c):
        J=s-M
        if J<m+1 or J>c:return ()
        return mul(bracket(M*c+f-v+1-J),wedge(c-1,J))

    @cache
    def free(s,c):
        if c<2:return ()
        terms=[(mul(wedge(c,i),K(s-i,c)),(-1)**i) for i in range(min(c+1,s-L)+1)]
        terms.append((extra(s,c),(-1)**(s-M-m)))
        rho=s-m-1
        if rho<=v:terms.append((tail(v,f,rho,c),-1))
        return total(terms)
    gen=top=zero=0
    for s in range(L,p+1):
        mu=(m,v,v)
        rho=s-m-1
        for g in range(2,s+2):
            val=total((mul(wedge(s,i),free(s,g-i)),(-1)**i)
                      for i in range(min(s+1,g-2)+1))
            assert min(hw(val).values(),default=0)>=0 and (g<=s or not val),(v,f,s,g)
            gen+=sum(val)
            if g==s:
                assert weights(val)==site(0,mu,s)
                zero+=sum(val)
            if g==s-1:
                a=site(1,mu,s).copy()
                a.subtract(times(site(0,mu,s),range(-s,s+1,2)))
                if rho==1:
                    h=max(0,2*v-f-1)
                    a.subtract(times(Counter({i:1 for i in range(-v,v+1,2)}),range(1-h,h,2)))
                assert weights(val)==a and val==last(v,f,rho),(v,f,rho,hw(val))
                assert min(hw(mul(val,(1,0,1))).values(),default=0)>=0
                top+=sum(val)
        assert min(hw(total([(K(s+1,s),1),(K(s,s+1),-1)])).values(),default=0)>=0
    print((v,f),"sites",L,p,"free dimensions, all and last two",gen,zero,top)
    involution.partial.cache_clear()
    involution.coeff.cache_clear()

if __name__=="__main__":
    for v,f in ((2,1),(2,2),(3,1),(3,2),(3,3),(4,1),(4,2),(5,1)):
        trial(v,f)
