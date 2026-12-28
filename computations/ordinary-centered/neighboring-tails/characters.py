"""Direct ordinary tests at the lower thresholds and for pure strings of fours."""
from functools import cache
from collections import Counter
import sys
from math import comb
from neighbors import top
sys.path.insert(0,"../root-contraction")
import involution
from cluster import add, mul, wedge, hw
from full import clean, ordinary

def accumulate(terms):
    val=()
    for pol,sign in terms:
        if pol: val=add(val,pol,sign)
    return clean(val)

def weights(poly):
    return Counter({len(poly)-1-2*i:v for i,v in enumerate(poly) if v})

def trial(nu):
    m=len(nu)
    L=m+2
    p=sum(nu)
    mu=tuple(sum(v>=j for v in nu) for j in range(1,nu[0]+1))
    end=min(p,L+(0 if nu[0]>=7 else 2))
    bound=comb(comb(end+2+m,end+1)+end,end+1)
    involution.BITS=bound.bit_length()+5
    involution.B=1<<involution.BITS
    @cache
    def K(n,c):
        if n<L or c<2:return ()
        a=clean(involution.direct(n,c,nu))
        if p<=8 and n<=L+1 and c<=L+1:
            assert a==clean(ordinary(n,c,nu))
        return a
    @cache
    def P(s,c):
        return accumulate((mul(wedge(c,j),K(s-j,c)),(-1)**j)
                          for j in range(min(c+1,s-L)+1))
    def gen(s,g):
        return accumulate((mul(wedge(s,i),P(s,g-i)),(-1)**i)
                          for i in range(min(g-2,s+1)+1))
    total=zero=one=0
    for s in range(L,end+1):
        for g in range(2,s+2):
            val=gen(s,g)
            assert min(hw(val).values(),default=0)>=0 and (g<=s or not val)
            total+=sum(val)
        b,c=top(mu,s-m)
        assert weights(gen(s,s))==b
        assert weights(gen(s,s-1))==c
        zero+=sum(b.values())
        one+=sum(c.values())
        assert min(hw(add(K(s+1,s),K(s,s+1),-1)).values(),default=0)>=0
    print(nu,"sites",L,end,"all generators and last two",total,zero,one)
    involution.partial.cache_clear()
    involution.coeff.cache_clear()

if __name__=="__main__":
    for nu in ((4,2,1),(4,4,2,1),(4,4,3,2,1),(4,4,4,2,1,1),(4,3,2,1),
               (4,3,2,1,1,1),(4,4,2,1,1,1),(4,4,2,1,1,1,1),
               (5,2,2,1,1,1),(5,2,2,1,1,1,1),(6,2,2,1,1,1,1),
               (7,2,2,1,1,1,1,1)):
        trial(nu)
