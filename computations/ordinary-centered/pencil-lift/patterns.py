"""Spanning tests for the marked tensor positions, before combining with X."""
from collections import Counter,deque
from itertools import product,permutations,combinations_with_replacement
from math import prod
assert __debug__
prime=1000003


def partitions(n,cap):
    if not n: yield ()
    for i in range(1,min(n,cap)+1):
        for tail in partitions(n-i,i):
            yield (i,)+tail


def sign(p):
    return (-1)**sum(x>y for j,x in enumerate(p) for y in p[j+1:])


def seeds(n,z,U):
    # A highest tensor in each partition. Symmetrize the long rows
    # after alternating all the columns, including the short tail.
    for row in partitions(n,n):
        if len(row)>z: continue
        columns=[sum(r>j for r in row) for j in range(row[0])]
        v={():1}
        for h in columns:
            v={a+p:x*sign(p) for a,x in v.items() for p in permutations(range(h))}
        y=Counter()
        for a,x in v.items():
            a=list(a)
            for i,r in enumerate(row):
                if r<=U: break
                ids=[sum(columns[:j])+i for j in range(r)]
                # Keep the sorted word as representative of the orbit sum.
                for k,b in zip(ids,sorted(a[k] for k in ids)): a[k]=b
            y[tuple(a)]+=x
        out={}
        for a,x in y.items():
            if not x: continue
            words={a}
            for i,r in enumerate(row):
                if r<=U: break
                ids=[sum(columns[:j])+i for j in range(r)]
                new=set()
                for p in set(permutations(a[k] for k in ids)):
                    for word in words:
                        word=list(word)
                        for k,b in zip(ids,p): word[k]=b
                        new.add(tuple(word))
                words=new
            for line in words: out[line]=x*pow(len(words),-1,prime)%prime
        assert out
        yield out


def rank(n,z,U):
    # Close the seed span under adjacent place permutations and simple
    # lowering of the Z letters. Row-reduced vectors suffice for closure.
    basis={}
    queue=deque(seeds(n,z,U))
    while queue:
        a=queue.popleft()
        while a:
            t=min(a)
            c=a[t]
            if t not in basis: break
            for k,x in basis[t].items():
                b=(a.get(k,0)-c*x)%prime
                if b: a[k]=b
                else: a.pop(k,None)
        if not a: continue
        v={k:x*pow(c,-1,prime)%prime for k,x in a.items()}
        basis[t]=v
        if len(basis)==z**n: break
        for i in range(n-1):
            queue.append({k[:i]+(k[i+1],k[i])+k[i+2:]:x for k,x in v.items()})
        for i in range(z-1):
            tmp=Counter()
            for k,x in v.items():
                for j,b in enumerate(k):
                    if b==i: tmp[k[:j]+(i+1,)+k[j+1:]]+=x
            queue.append({k:x%prime for k,x in tmp.items() if x%prime})
    assert len(basis)==z**n
    return len(basis)


if __name__=="__main__":
    print("prime",prime,"using small cutoffs to test both parts of the decomposition")
    for z,n in ((2,5),(2,7),(3,4),(3,5)):
        for U in (1,2,3):
            print("letters positions cutoff",z,n,U,"rank",rank(n,z,U),"of",z**n)
