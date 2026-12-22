"""Search for failure of the mixed comparison, including the unproved region.
Arbitrary precision. Two separate alternants, one on the complete partitions,
the other on the tail using multisets and slot counts.
"""
import sys
from pathlib import Path
from collections import Counter
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here.parent/d) for d in ('sum-bound','polarized-quotient')]
from mixed import coefficient
assert __debug__

from itertools import permutations
from functools import cache
from characters import orbits, partitions, normal
@cache
def W(P):
    f= {}
    for t in permutations(range(len(P)+1)):
        p=[v+t[i]-i for i,v in enumerate(P,1)]
        if min(p,default=0)>=0:
            k=normal(p)
            f[k]=f.get(k,0)+(-1)**sum(i>j for r,i in enumerate(t) for j in t[r+1:])
    return f
@cache
def F(n,s,P):
    if n*s<sum(P)+P[0] or n<=len(P):return 0
    v=sum(m*sum(orbits(p,1,s)[:n+1]) for p,m in W(P).items())
    assert v>=0
    return v
def H(n,s,P):
    return F(n,s,P)-F(n-1,s,P)-F(n,s-1,P)+F(n-1,s-1,P)

def run(upper,lo,hi,side):
    c=Counter()
    for p in range(1,upper+1):
        for z in partitions(p,hi):
            if len(z)<lo: continue
            for b in range(len(z)+2, min(side,z[0])+1):
                for a in range(max(len(z)+1,(p+z[0]+b-1)//b),b):
                    k,l=H(b,a,z),H(a,b,z)
                    for name,cond in (
                        ('compared', True),
                        ('past_bound',sum(z[:2])>=a+b),
                        ('past_bound_source',sum(z[:2])>=a+b and l>0),
                        ('past_bound_tied_positive',sum(z[:2])>=a+b and l==k>0),
                        ('incomplete_square',(a-1)*(b-1)<p+z[0]),
                        ('strict',k>l),
                        ('strict_with_source',k>l>0)):
                        if cond: c[name]+=1
                    if a*b<=32:
                        for i,j in [(b,a),(a,b)]:
                            for r,s in [(i,j),(i-1,j),(i,j-1),(i-1,j-1)]:
                                assert coefficient(r,s,z)==F(r,s,z),(r,s,z)
                                c['full_alternants']+=1
                    assert k>=l>=0,(a,b,z,k,l)
        W.cache_clear()
        F.cache_clear()
    print('tail size <=',upper,'length',lo,'to',hi,'b <=',side,dict(sorted(c.items())),flush=True)
    orbits.cache_clear()
if __name__=='__main__':
    run(39,1,3,14)
    run(26,4,5,14)
