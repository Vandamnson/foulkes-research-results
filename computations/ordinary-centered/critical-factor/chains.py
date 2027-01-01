"""Small modular checks with the rational Gelfand-Tsetlin formulas."""
from functools import lru_cache
from itertools import product
from math import prod

P = 1000003


def add(a, b, c=1):
    for k,v in b.items():
        x = (a.get(k,0)+c*v)%P
        if x: a[k] = x
        else: a.pop(k,None)
    return a


def chains(lam, wt):
    if len(lam) == 1:
        if lam == wt: yield (lam,)
        return
    t = sum(wt[:-1])
    for row in product(*(range(b,a+1) for a,b in zip(lam,lam[1:]))):
        if sum(row) == t:
            for stem in chains(row,wt[:-1]):
                yield stem+(lam,)


@lru_cache(maxsize=35000)
def simple(k, inc, chain):
    # Rows are indexed from 1, k = size of the changed row.
    a = chain[k-1]
    left = chain[k-2] if k>1 else ()
    right = chain[k]
    other = right if inc==1 else left
    result = {}
    for i,t in enumerate(a):
        u = t+inc
        if not right[i]>=u>=right[i+1]: continue
        if i and u>left[i-1]: continue
        if i<len(left) and u<left[i]: continue
        b=a[:i]+(u,)+a[i+1:]
        num = prod(t-i-s+j for j,s in enumerate(other))
        den = prod(t-i-s+j for j,s in enumerate(a) if j!=i)
        val = (num*pow(den,-1,P)*(-inc))%P
        if val: result[chain[:k-1]+(b,)+chain[k:]]=val
    return result


def root(i,j,v):
    assert i!=j
    if abs(i-j)==1:
        v1 = {}
        for chain,c in v.items():
            add(v1,simple(min(i,j),j-i,chain),c)
        return v1
    k = j+(1 if i>j else -1)
    return add(root(i,k,root(k,j,v)),root(k,j,root(i,k,v)),-1)


def swap(k,deg,v):
    # At equal weights, sum (-1)^j F^j E^j / (j!)^2 gives the Weyl reflection.
    acc = {}
    c = (-1)**(deg%2)
    j=0
    while v:
        t = v
        for _ in range(j):
            t = root(k+1,k,t)
        add(acc,t,c)
        j+=1
        c = -c*pow(j*j,-1,P)%P
        v = root(k,k+1,v)
    return acc


def nullspace(vectors):
    pivots = {}
    for i,v in enumerate(vectors):
        u = {i:1}
        while v:
            k = max(v)
            if k not in pivots:
                c=pow(v[k],-1,P)
                pivots[k] = add({},v,c),add({},u,c)
                break
            a,b = pivots[k]
            c=-v[k]
            add(v,a,c)
            add(u,b,c)
        if not v: yield u


def impose(basis, fn):
    out=[]
    for weights in nullspace(fn(v) for v in basis):
        elem={}
        for i,c in weights.items():
            add(elem,basis[i],c)
        out.append(elem)
    return out


def verify(ch):
    x={ch:1}
    wt=[sum(c)-sum(p) for c,p in zip(ch,((),)+ch[:-1])]
    for i in range(1,len(ch)):
        e=root(i,i+1,x)
        f=root(i+1,i,x)
        comm=add(root(i,i+1,f),root(i+1,i,e),-1)
        assert comm==add({},x,wt[i-1]-wt[i])
        if wt[i-1]==wt[i]:
            assert swap(i,wt[i],swap(i,wt[i],x))==x
