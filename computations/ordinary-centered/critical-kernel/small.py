"""Finite small cases. Cross-check Newton iteration with permutation cycle enumeration."""
from evaluation import cache,product,prod,factorial
from increments import ordinary,weight
from blocks import partitions
from collections import Counter
from itertools import permutations

@cache
def traces(cycles,cap,wt):
    if not wt:return 1
    if not cycles or sum(wt)>sum(cycles)*cap:return 0
    d=cycles[0]
    return sum(traces(cycles[1:],cap,tuple(sorted((v-d*t for v,t in zip(wt,u)
                                                  if v!=d*t),reverse=True)))
               for u in product(*(range(min(cap,w//d)+1) for w in wt)) if sum(u)<=cap)

@cache
def burnside(outer,cap,wt):
    num=0
    for cyc in partitions(outer,outer,outer):
        z=prod(i**j*factorial(j) for i,j in Counter(cyc).items())
        num+=factorial(outer)//z*traces(cyc,cap,wt)
    assert num%factorial(outer)==0
    return num//factorial(outer)

def direct(n,c,lam):
    # Weyl alternation with a new permutation enumeration. The first
    # exponent is implicit after checking it is nonnegative.
    acc=0
    for u in permutations(range(len(lam))):
        v=[t+u[i]-i for i,t in enumerate(lam)]
        if min(v)<0:continue
        sign=(-1)**sum(s>t for i,t in enumerate(u) for s in u[:i])
        acc+=sign*burnside(n,c,tuple(sorted(filter(None,v[1:]),reverse=True)))
    assert acc==ordinary(n,c,lam)
    return acc

def check(a,d):
    total=flat=0
    for m in range(a+1,d+1):
        for nu in partitions(d-m,m,a-2):
            for b in range(a+1,m+1):
                if a*b-d<m:continue
                lam=(a*b-d,m)+nu
                left=direct(a,b,lam)
                right=direct(b,a,lam)
                assert 0<=left<=right,(a,b,lam,left,right)
                total+=1
                flat+=left==right
    print(a,d,total,flat,total-flat,flush=True)
    weight.cache_clear();burnside.cache_clear();traces.cache_clear()

if __name__=='__main__':
    print('a size cases equal strict')
    for delta in (2,3):
        for a in range(3,3+delta):check(a,2*a+delta)
