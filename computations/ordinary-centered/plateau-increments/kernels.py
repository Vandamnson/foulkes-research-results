"""Exact binary-alphabet tests for maximal-site extraction and filling linear brackets."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import comb, gcd


def rank(columns):
    basis = {}
    for c in columns:
        v = {i:x for i,x in c.items() if x}
        while v:
            key = min(v)
            if key not in basis:
                basis[key] = v
                break
            row = basis[key]
            tmp = {k:row[key]*v.get(k,0)-v[key]*row.get(k,0)
                   for k in row.keys() | v.keys()}
            g = gcd(*tmp.values()) or 1
            v = {k:a//g for k,a in tmp.items() if a}
    return len(basis)


def words(p, n):
    return combinations_with_replacement(
        sorted((j,t-j) for t in range(1,p+1) for j in range(t+1)),n)


def derivative(w):
    out = Counter()
    for i, (x,y) in enumerate(w):
        if x+y==1:
            continue
        for l,r in enumerate((x,y)):
            if r:
                z = (x-int(l==0),y-int(l==1))
                out[l,tuple(sorted(w[:i]+(z,)+w[i+1:]))] += r
    return out


def extract(w,p):
    return Counter((u,w[:i]+w[i+1:]) for i,u in enumerate(w) if sum(u)==p)


def linear(v,w,e):
    a,b = v
    return Counter({((a-j,b-e+j),tuple(sorted(w+((1,0),)*j+((0,1),)*(e-j)))):
                    comb(a,j)*comb(b,e-j) for j in range(max(0,e-b),min(e,a)+1)})


def test():
    counts = Counter()
    for p in range(1,5):
        for q in range(1,6):
            blocks = defaultdict(list)
            for w in words(p,q):
                blocks[sum(x for x,y in w),sum(y for x,y in w)].append(w)
            for ws in blocks.values():
                ds,combined,small=[],[],[]
                for w in ws:
                    D = derivative(w)
                    E = extract(w,p)
                    before,after=Counter(),Counter()
                    for (l,t),c in D.items():
                        for (u,z),m in extract(t,p).items(): before[l,u,z]+=c*m
                    for (u,t),c in E.items():
                        for (l,z),m in derivative(t).items(): after[l,u,z]+=c*m
                    assert before==after
                    ds.append(D)
                    if not E: small.append(D)
                    combined.append({**D,**{(2,k):v for k,v in E.items()}})
                    counts['monomials extracted'] += 1
                dim=len(ws)-rank(ds)
                old=len(small)-rank(small)
                assert dim>=old and len(ws)-rank(combined)==old
                counts['positive new kernels'] += dim>old
                counts['extraction weights'] += 1
    for n in range(1,5):
        for p in range(1,4):
            for e in (1,2,4):
                i=n+1+e
                blocks=defaultdict(list)
                for w in words(p,n):
                    for x in range(i+1):
                        v=(x,i-x)
                        T=linear(v,w,e)
                        before,after=Counter(),Counter()
                        for (l,b),c in derivative(w).items():
                            for (z,t),m in linear(v,b,e).items(): before[l,z,t]+=c*m
                        for (z,b),c in T.items():
                            for (l,t),m in derivative(b).items(): after[l,z,t]+=c*m
                        assert before==after
                        blocks[x+sum(a for a,b in w),sum(a+b for a,b in w)].append(T)
                        counts['linear columns']+=1
                for cols in blocks.values():
                    assert rank(cols)==len(cols)
                    counts['linear weights']+=1
    for key,val in sorted(counts.items()): print(key,val)


if __name__=='__main__': test()
