"""Finite Taylor coefficient tests of the product action with cancellations.
A subset mask names the directions differentiated once. Only invariant
masks of total weight zero can multiply nontrivially on the fixed list.
"""
from itertools import product
from random import Random
from collections import Counter

def subs(mask):
    bits=mask
    while True:
        yield bits
        if not bits:
            break
        bits=(bits-1)&mask

def audit(weights,input_weight):
    n=len(weights)
    full=(1<<n)-1
    weight={b:sum(v for j,v in enumerate(weights) if b>>j&1)
            for b in range(full+1)}
    assert weight[full]+input_weight==0
    zeros=[i for i,w in weight.items() if not w]
    data=[i for i,w in weight.items() if w+input_weight==0]
    assert all(weight[full-i]==0 for i in data)
    # A deletion preserves the mixed u argument even in order zero.
    assert len(set(subs(full)))==2**n
    lower=Counter()
    pairs={i:[(j,i-j) for j in subs(i) if weight[j]==0] for i in data}
    def act(a,b):
        return {i:sum(a[j]*b[q] for j,q in pairs[i]) for i in data}
    def mul(a,b):
        return {i:sum(a[j]*b[i-j] for j in subs(i) if weight[j]==0)
                for i in zeros}
    def nil(a,b):
        return {i:sum(a[j]*b[q] for j,q in pairs[i] if j) for i in data}
    def rand(indices):
        return {i:rng.randrange(-5,6) for i in indices}
    a,b,f=rand(zeros),rand(zeros),rand(data)
    assert act(a,act(b,f))==act(mul(a,b),f)==act(b,act(a,f))
    assert nil(a,nil(b,f))==nil(b,nil(a,f))
    for i in data:
        assert all(q in pairs for _,q in pairs[i])
        for j,q in pairs[i]:
            if j:
                assert q.bit_count()<i.bit_count()
                lower['strict']+=1
    for z in range(n+1):
        f=nil(rand(zeros),f)
        assert all(not v or i.bit_count()>=z+1 for i,v in f.items())
    assert not any(f.values())
    return len(data),lower['strict']

rng=Random(1281)
counts=Counter()
for d in range(2,10):
    for positive in range(3):
        # Include the edge m=d+1 and choices of other auxiliary weights.
        for m in range(d+2):
            weights=[d]+[-1]*m+[1]*positive
            n,z=audit(weights,-sum(weights))
            counts['mixed']+=1
            counts['data operations']+=n
            counts['nontrivial lower terms']+=z
            counts['at least d misses']+=int(m>=d)
for m,x in product(range(5),range(3)):
    w=[-1]*m+[1]*x
    audit(w,-sum(w))
for d in range(2,25):
    for m in range(d):
        assert all(d-j!=0 for j in range(m+1))
        counts['short']+=1
for k,n in sorted(counts.items()):
    print(k,n)
print('All product, filtration and deletion tests passed.')
