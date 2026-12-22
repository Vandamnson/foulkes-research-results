"""Weyl alternation after the symmetric-group cycle index, in six letters."""
from functools import cache
from itertools import permutations
from math import prod,factorial
from collections import Counter
assert __debug__

def parts(n,k):
    if not n:
        yield ()
        return
    for i in range(min(k,n),0,-1):
        for rest in parts(n-i,i):
            yield (i,)+rest

def z(cycles):
    return prod(k**v*factorial(v) for k,v in Counter(cycles).items())

def sign(p):
    return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])

@cache
def reduce_weight(rows,target):
    if target<0 or target>sum(k*m for k,m in rows):return ()
    if not target:return ((rows,1),)
    k,m=rows[-1]
    out=Counter()
    for i in range(min(target//k,m)+1):
        for tail,c in reduce_weight(rows[:-1],target-k*i):
            v=tuple(sorted(tail+((k,m-i),))) if m>i else tail
            out[v]+=c
    return tuple(out.items())

@cache
def weight(rows,col):
    if len(col)<=1:return 1
    return sum(c*weight(left,col[1:]) for left,c in reduce_weight(rows,col[0]))

def coefficient(outer,inner,lam):
    assert sum(lam)==outer*inner
    weights=Counter()
    for p in permutations(range(len(lam))):
        w=tuple(sorted((v+p[i]-i for i,v in enumerate(lam)),reverse=True))
        if min(w)>=0:weights[w]+=sign(p)
    vals=[]
    for cycles in parts(outer,outer):
        rows=tuple(sorted((k,inner) for k in cycles))
        s=sum(c*weight(rows,w) for w,c in weights.items() if c)
        vals.append((factorial(outer)//z(cycles),s))
        weight.cache_clear()
        reduce_weight.cache_clear()
    assert sum(c for c,_ in vals)==factorial(outer)
    ans,r=divmod(sum(c*s for c,s in vals),factorial(outer))
    assert not r and ans>=0
    print('outer',outer,'inner',inner,'lambda',lam,'cycle classes',len(vals),
          'identity trace',vals[-1][1],'multiplicity',ans,flush=True)
    return ans

if __name__=='__main__':
    lam=(14,8,8,8,8,8)
    assert coefficient(6,9,lam)==1
    assert coefficient(9,6,lam)>=1
