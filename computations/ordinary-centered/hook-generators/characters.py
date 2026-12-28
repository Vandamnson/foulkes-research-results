"""Independently invert the ordinary characters in both degrees."""
import sys
from collections import Counter
from math import comb
from functools import cache
sys.path.insert(0,"../root-contraction")
import involution
from cluster import mul, wedge
from full import ordinary, clean
from residue import schur, predict

def weights(a):
    return {len(a)-1-2*i:v for i,v in enumerate(a) if v}

def accumulate(total,f,sign):
    for k,x in f.items(): total[k]+=sign*x

def trial(nu):
    p=sum(nu)
    L=len(nu)+2
    q=nu[0]
    mu=tuple(sum(x>=j for x in nu) for j in range(1,q+1))
    # Allow sufficient radix even for all calls at n=c=p+1.
    bound=comb(comb(p+2+len(nu),p+1)+p,p+1)
    involution.BITS=bound.bit_length()+1
    involution.B=1<<involution.BITS
    @cache
    def K(n,c):
        if n<L or c<q-1:return ()
        val=clean(involution.direct(n,c,nu))
        if p<=8 and n<=L+1 and c<=L+1: assert val==clean(ordinary(n,c,nu))
        return val
    def gen(s,g):
        v=Counter()
        for i in range(g-q+2):
            c=g-i
            for j in range(min(c+1,s-L)+1):
                a=mul(wedge(s,i),mul(wedge(c,j),K(s-j,c)))
                accumulate(v,weights(a),(-1)**(i+j))
        assert all(x>=0 and v[-k]==x for k,x in v.items())
        assert all(x>=v[k+2] for k,x in v.items() if k>=0)
        return {k:x for k,x in v.items() if x}
    y0=schur(0,mu)
    y1=schur(1,mu)
    if mu[1]>sum(mu[2:]):
        assert not y0 and y1==predict(mu)
    tot0=tot1=0
    for s in range(L,p+1):
        a,b=gen(s,s),gen(s,s-1)
        tot0+=sum(a.values())
        tot1+=sum(b.values())
        assert a=={k:x for (j,k),x in y0.items() if j==s}
        val=Counter(b)
        for k,x in a.items():
            for d in range(-s,s+1,2):val[k+d]+=x
        assert dict(val)=={k:x for (j,k),x in y1.items() if j==s}
    checks=0
    for a in range(L,p+1):
        diff=Counter(weights(K(a+1,a)))
        accumulate(diff,weights(K(a,a+1)),-1)
        assert all(diff[k]>=diff[k+2] for k in range(0,max(diff,default=-1)+1))
        checks+=1
    print(nu,"dimensions",tot0,tot1,"adjacent comparisons",checks)
    involution.partial.cache_clear()
    involution.coeff.cache_clear()

if __name__=="__main__":
    for nu in ((3,2,1),(3,2,2,1),(3,2,1,1),(3,3,2,1),(3,3,3,2,1),
               (4,3,2,1,1),(4,2,2,1,1,1),(4,3,2,2,1,1),(5,2,2,2,1,1,1,1,1)):
        trial(nu)
