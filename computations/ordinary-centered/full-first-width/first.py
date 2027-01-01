"""Exact finite check at width a+1 by the power-sum expansion of outer h_n."""
from itertools import permutations,combinations_with_replacement
from functools import cache
from collections import Counter

assert __debug__

def lower(beta,total,step):
    if not beta:
        if total==0:yield ()
        return
    for a in range(min(beta[0]//step,total)+1):
        for c in lower(beta[1:],total-a,step):
            yield (beta[0]-a*step,)+c

@cache
def weight(n,d,alpha):
    if n==0:return int(not any(alpha))
    out=0
    for j in range(1,n+1):
        for rem in lower(alpha,d,j):
            out+=weight(n-j,d,tuple(sorted(rem,reverse=True)))
    assert out%n==0
    return out//n

def schur(n,d,shape):
    assert sum(shape)==n*d and min(shape)>0
    out=0
    for p in permutations(range(len(shape))):
        sign=(-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
        powers=tuple(z-i+p[i] for i,z in enumerate(shape))
        if min(powers)>=0:
            out+=sign*weight(n,d,tuple(sorted(powers,reverse=True)))
    assert out>=0
    return out

def check(n):
    totals=Counter()
    for l in range(n-2):
        for more in combinations_with_replacement(range(1,n+1),l):
            tail=(n,)+more[::-1]
            shape=(n*(n-1)-sum(tail),)+tail
            assert shape[0]>=n
            s=schur(n-1,n,shape)
            t=schur(n,n-1,shape)
            assert t>=s
            totals['all']+=1
            totals['equal']+=int(t==s)
            totals['strict']+=int(t>s)
            totals['tied']+=int(n in more)
            totals['tied strict']+=int(n in more and t>s)
    print(n,dict(totals),flush=True)
    weight.cache_clear()

if __name__=='__main__':
    for n in range(3,7):
        check(n)
