"""Exact small checks on the permutation equations in Section 7 of Proof.md.

Work in the multilinear weight on n+1 distinct letters. Position 0 is x.
Projecting to zero under each symmetrizer in D+1 of the remaining positions
imposes the first-row bound D. We impose the exterior equations directly
on this subspace, without using the content formula to compute the rank.
"""
from functools import cache
from itertools import combinations, permutations
from math import factorial, gcd

assert __debug__


def parts(n, cap):
    if n==0:
        yield ()
    for k in range(1, min(n,cap)+1):
        for rest in parts(n-k,k):
            yield (k,)+rest


def swap(word,i,j):
    v = list(word)
    v[i],v[j] = v[j],v[i]
    return tuple(v)


def reduce_row(row,basis):
    while row:
        j = min(row)
        if j not in basis:
            basis[j] = row
            return
        prev = basis[j]
        a,b = prev[j],row[j]
        tmp = {i:a*row.get(i,0)-b*prev.get(i,0) for i in prev.keys()|row.keys()}
        g = gcd(*tmp.values())
        row = {i:v//g for i,v in tmp.items() if v}


@cache
def row_bound(n,d):
    words = tuple(permutations(range(n+1)))
    basis = {}
    for slots in combinations(range(1,n+1),d+1):
        # Project onto the symmetric part. One equation per orbit suffices.
        for w in words:
            entries = tuple(w[s] for s in slots)
            if entries != tuple(sorted(entries)):
                continue
            row = {}
            for assignment in permutations(entries):
                v = list(w)
                for s,x in zip(slots,assignment):
                    v[s]=x
                row[tuple(v)] = 1
            reduce_row(row,basis)
    return words, basis


def kernel(n,d,profile):
    words, fixed = row_bound(n,d)
    basis = fixed.copy()
    start = 1
    for m in profile:
        for i in range(start,start+m-1):
            for w in words:
                if w[i]<w[i+1]:
                    reduce_row({w:1,swap(w,i,i+1):1},basis)
        for w in words:
            if w[0]>min(w[start:start+m]):
                continue
            # Antisymmetrize x together with this alternating block.
            row = {w:1}
            for i in range(start,start+m):
                row[swap(w,0,i)] = -1
            reduce_row(row,basis)
        start += m
    return factorial(n+1)-len(basis)


def main():
    trials = controls = 0
    for n in range(1,6):
        for d in range(1,n+1):
            for u in range(d,n+1):
                for p in parts(u,u):
                    if len(p)<d:
                        continue
                    size = kernel(n,d,p)
                    if len(p)>d:
                        assert size==0, (n,d,p,size)
                        trials += 1
                    elif u==n:
                        assert size>0, (n,d,p,size)
                        controls += 1
    print('Zero joint kernels above the first-row bound:',trials)
    print('Nonzero controls at equality, covering all positions:',controls)


if __name__=='__main__':
    main()
