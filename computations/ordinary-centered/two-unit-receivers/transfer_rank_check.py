"""Exact modular rank tests for rational site transfers with a common matrix.

These tests give characteristic-zero full column rank where reported.
The finite parameters probe features of the map, not its asymptotic onset.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import permutations
from math import comb

P = 1_000_003


@cache
def compositions(n, r):
    if n < 0:
        return ()
    if r == 1:
        return ((n,),)
    return tuple((i,) + tail for i in range(n+1)
                 for tail in compositions(n-i, r-1))


@cache
def local(d, b, nx, ny):
    return tuple(x+y for x in compositions(d+b, nx)
                 for y in compositions(b, ny))


def input_words(ds, b, nx, ny, k, sign, prefix=()):
    """One representative per character orbit on the last N letters."""
    if not ds:
        if not b:
            yield prefix
        return
    for i in range(max(0, -ds[0]), b+1):
        for a in local(ds[0], i, nx, ny):
            if len(prefix)>k and (a<prefix[-1] or sign<0 and a==prefix[-1]):
                continue
            yield from input_words(ds[1:], b-i, nx, ny, k, sign, prefix+(a,))


@cache
def orbits(suffix, sign):
    out = {}
    for pi in permutations(range(len(suffix))):
        t = tuple(suffix[i] for i in pi)
        out[t] = sign**sum(i>j for a, i in enumerate(pi) for j in pi[a+1:])
    return out


def move(word, i, p, nx, positive):
    for c in range(len(word[0])):
        if positive and c>=nx:
            break
        a, b, sign = (i, p, 1) if c<nx else (p, i, -1)
        value = word[a][c]
        if value:
            result = list(word)
            for j, shift in [(a,-1),(b,1)]:
                t = list(result[j])
                t[c] += shift
                result[j] = tuple(t)
            yield tuple(result), sign*value


def map_column(w,k,m,u,sign,nx,positive):
    poly = {((),w[:k]+s):v for s,v in orbits(w[k:],sign).items()}
    for p in range(k,k+m):
        for _ in range(u):
            new = defaultdict(int)
            for (terms,word),v in poly.items():
                for i in range(k):
                    for j in range(i,k):
                        new_terms = tuple(sorted(terms+(k*i+j,)))
                        for w1, c1 in move(word,i,p,nx,positive):
                            for w2, c2 in move(w1,j,p,nx,positive):
                                new[new_terms,w2] += (1+(i!=j))*v*c1*c2
            poly = {k:v for k,v in new.items() if v}
    return poly


def add_column(basis,vec):
    current = {k:v%P for k,v in vec.items() if v%P}
    while current:
        pivot = min(current)
        c = current[pivot]
        if pivot not in basis:
            inv = pow(c,-1,P)
            basis[pivot] = {k:w*inv%P for k,w in current.items()}
            return
        for k,w in basis[pivot].items():
            v = (current.get(k,0)-c*w)%P
            if v:
                current[k] = v
            else:
                current.pop(k,None)


def check(k,L,d,N,m,u,nx,ny,b,sign,expect=True):
    ds = (d+L,)*k+(d,)*N
    bases = [{}, {}, {}]
    total = neg = 0
    for w in input_words(ds,b,nx,ny,k,sign):
        total += 1
        full = map_column(w,k,m,u,sign,nx,False)
        pos = map_column(w,k,m,u,sign,nx,True)
        specialized = defaultdict(int)
        neg += full!=pos
        for (terms,v),c in full.items():
            # The term records exactly the surplus lost by each donor.
            drops = Counter(i for t in terms for i in divmod(t,k))
            expected = tuple(ds[i]-drops[i]+2*u*(k<=i<k+m)
                             for i in range(k+N))
            assert tuple(sum(t[:nx])-sum(t[nx:]) for t in v) == expected
            if all(r==s for r,s in [divmod(t,k) for t in terms]):
                specialized[v] += c
        for basis,column in zip(bases,(full,pos,specialized)):
            add_column(basis,column)
    r = tuple(map(len,bases))
    if expect:
        assert total and r[:2]==(total,total), (total,r)
    print((k,L,d,N,m,u,nx,ny,b,sign),total,*r,neg,flush=True)
    return (total,*r,neg)


if __name__ == '__main__':
    print('(k,L,d,N,m,u,nx,ny,b,sign) columns full positive I changed')
    for sign in (1,-1):
        check(2,4,0,2,1,1,2,1,1,sign)
        check(2,6,0,2,1,1,2,1,2,sign)
        check(2,4,-1,2,1,1,2,2,2,sign)
        check(2,4,1,2,1,1,2,1,0,sign)

    check(2,6,0,4,2,1,2,1,1,1)
    check(2,6,0,2,1,2,2,1,1,1)
    check(3,4,0,2,1,1,2,1,1,1)

    # No single donor can pay all the requested transfers.
    check(2,3,0,4,2,1,2,1,1,1)
    check(3,4,0,6,3,1,2,1,0,1)
    assert check(3,2,0,4,2,1,2,1,0,1)[:4] == (27,27,27,26)
    # An integral witness that fixing G=I can fail at small parameters.
    # Alternating determinant in the three binary quadratic rows = product of brackets.
    image = Counter()
    for pi in permutations(range(3)):
        s = (-1)**sum(i>j for a,i in enumerate(pi) for j in pi[a+1:])
        w = tuple((2-i,i,0) for i in pi) + ((0,0,0),)*4
        for key,c in map_column(w,3,2,1,1,2,False).items():
            image[key] += s*c
    surviving = {k:c for k,c in image.items() if c}
    assert surviving
    assert all(any(t//3!=t%3 for t in ts) for ts,w in surviving)
    print('integral diagonal-kernel witness, nonzero common-matrix terms', len(surviving))
