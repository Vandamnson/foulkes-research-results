"""Finite checks of the distinct-label complexes and the support filtration.
All entries at generic examples are integral. Full modular rank of a matrix
certifies full rank over the complex numbers for that example.
"""
from collections import Counter
from functools import cache
from itertools import combinations,combinations_with_replacement,permutations,product
from math import comb,perm,isqrt
from random import Random

P = 1000003
assert all(P%i for i in range(2,isqrt(P)+1))

def add(w,k,x):
    v = (w.get(k,0)+x)%P
    if v:
        w[k]=v
    else:
        w.pop(k,None)

class Basis:
    def __init__(self):
        self.cols = {}

    def __len__(self):
        return len(self.cols)

    def insert(self,v):
        v = {k:t%P for k,t in v.items() if t%P}
        while v:
            i = min(v)
            d = v[i]
            if i not in self.cols:
                u = pow(d,-1,P)
                self.cols[i] = {k:(u*x)%P for k,x in v.items()}
                return True
            for k,x in self.cols[i].items():
                add(v,k,-d*x)
        return False

def example(n,p):
    rng = Random(671028+n*1000+p)
    # [B | I]. Last p columns are dense on the kernel, first n-p standard.
    A = [[rng.randrange(1,1000) for _ in range(n-p)]+
         [int(i==j) for j in range(p)] for i in range(p)]
    rows = [{i:1} for i in range(n-p)]
    rows.extend({i:-a[i] for i in range(n-p)} for a in A)
    for a in A:
        for j in range(n-p):
            assert sum(t*row.get(j,0) for t,row in zip(a,rows))==0
    return A,rows

def words(n,p,l,q):
    for omit in combinations(range(l),q):
        for rows in product(range(-p,0),repeat=q):
            for labels in permutations(range(n),l-q):
                it = iter(labels)
                yield tuple(rows[omit.index(t)] if t in omit else next(it)
                            for t in range(l))

def boundary(A,word):
    sign = 1
    for t,s in enumerate(word):
        if s<0:
            for i,v in enumerate(A[-s-1]):
                if v and i not in word:
                    yield word[:t]+(i,)+word[t+1:],sign*v
            sign *= -1

def chi(n,p,l):
    return sum((-1)**q*comb(l,q)*(p**q)*perm(n,l-q) for q in range(l+1))

def complex_check(n,p,l):
    A,_ = example(n,p)
    previous = 0
    ranks = []
    for q in range(l,0,-1):
        basis = Basis()
        dim = 0
        for w in words(n,p,l,q):
            dim += 1
            col = dict(boundary(A,w))
            check = Counter()
            for y,c in col.items():
                for x,d in boundary(A,y):
                    check[x] += d*c
            assert not any(check.values())
            basis.insert(col)
        assert dim==comb(l,q)*p**q*perm(n,l-q)
        assert previous+len(basis)==dim,(n,p,l,q,dim,previous,len(basis))
        previous = len(basis)
        ranks.append(previous)
    dim0 = perm(n,l)-previous
    assert dim0==chi(n,p,l)
    print('complex',n,p,l,'ranks descending',ranks,'cokernel',dim0)

def project(rows,word,symmetric=False):
    v = {():1}
    for j in word:
        nxt = {}
        for x,d in v.items():
            for y,c in rows[j].items():
                w = x+(y,)
                if symmetric:
                    w=tuple(sorted(w))
                add(nxt,w,d*c)
        v = nxt
    return v

def patterns(d,k,prefix=()):
    if len(prefix)==d:
        yield prefix
        return
    for x in range(min(k,max(prefix,default=-1)+2)):
        yield from patterns(d,k,prefix+(x,))

def projected(n,p,d,K):
    _,rows = example(n,p)
    basis = Basis()
    pred = count = 0
    for pattern in patterns(d,K):
        ll = list(Counter(pattern).values())
        l = ll.count(1)
        h = len(ll)-l
        pred += perm(n,h)*chi(n-h,p,l)
    for nz in range(p+1):
        for w in product(range(n),repeat=d):
            u = set(w)
            if len(u)>K or sum(x>=n-p for x in u)!=nz:
                continue
            basis.insert(project(rows,w))
            count += 1
    return count,len(basis),pred

def sparse(n,p,d,K):
    count,rk,pred = projected(n,p,d,K)
    print('sparse',n,p,d,K,'words',count,'rank',rk,'prediction',pred)
    assert rk==pred

def division(n,p,d,K,M):
    _,rows = example(n,p)
    a = n-1
    def allowed(w):
        c = Counter(i for i in w if i!=a)
        return len(c)<=K and len(c)+max(c.values(),default=0)<=M
    f = Basis()
    for w in combinations_with_replacement(range(n),d):
        if allowed(w):
            f.insert(project(rows,w,True))
    e = Basis()
    for w in combinations_with_replacement(range(n),d+1):
        if allowed(w):
            e.insert(project(rows,w,True))
    old = len(e)
    for w in combinations_with_replacement(range(n-p),d):
        e.insert(project(rows,w+(a,),True))
    # Multiplication by the nonzero a-th coordinate is injective. Its
    # intersection with the degree-(d+1) filtration is computed by ranks.
    inter = old+comb(n-p+d-1,d)-len(e)
    return len(f),inter

if __name__=='__main__':
    for case in [(5,1,2),(7,1,3),(7,2,2),(8,2,3),(9,2,3),(9,3,2),
                 (10,3,3),(7,1,4)]:
        complex_check(*case)
    for case in [(7,1,3,2),(8,2,3,2),(8,2,4,2),(9,1,4,3),
                 (10,3,3,2),(7,1,5,2),(7,1,4,3)]:
        sparse(*case)
    # Negative control well outside the hypothesis, over the same finite field.
    counts = projected(7,2,3,2)
    assert counts==(133,90,91)
    print('outside small-support range, modular check',counts)
    ntests=0
    for n,p,K in [(7,1,2),(7,2,2),(8,2,2),(8,1,3)]:
        for d in range(2,5):
            for M in range(2,d+3):
                x,y = division(n,p,d,K,M)
                assert x==y,(n,p,d,K,M,x,y)
                ntests += 1
    print('division tests',ntests)
