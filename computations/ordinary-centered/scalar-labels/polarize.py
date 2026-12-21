"""Exact, fully symmetrized affine polynomials for Lemma 3.

Keys in an averaged polynomial are sorted lists of (x,y,z) exponents.
The basis element is the average, not the sum, over site permutations.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product, permutations, combinations_with_replacement
from math import comb, prod


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def clean(v):
    return {x:y for x, y in v.items() if y}


def multiply(u, v):
    out = defaultdict(int)
    for i, x in u.items():
        for j, y in v.items():
            out[add(i,j)] += x*y
    return clean(out)


def multi(n, v):
    result = 1
    for k in v:
        result *= comb(n, k)
        n -= k
    return result


@cache
def split(v, r, a):
    # For r=2 enumerate the full polarization before grouping the slots.
    assert sum(v) <= r*a
    if r == 1:
        return (((v,), F(1)),)
    assert r == 2
    out = defaultdict(F)
    for first in product(*(range(i+1) for i in v)):
        second = tuple(x-y for x,y in zip(v,first))
        if max(sum(first),sum(second)) <= a:
            out[tuple(sorted((first,second)))] += F(multi(a,first)*multi(a,second),
                                                     multi(2*a,v))
    assert sum(out.values()) == 1
    return tuple(out.items())


def lift(f, m, r, a):
    n = len(next(iter(f)))
    def letter(i, s):
        return tuple(int(3*i+s == j) for j in range(3*(n+2)))
    def delta(i, s):
        return {letter(i,s):1,letter(n+1,s):-1}
    def minor(i, s):
        u = multiply(delta(n,0),delta(i,s))
        for k, v in multiply(delta(i,0),delta(n,s)).items():
            u[k] = u.get(k,0)-v
        return clean(u)
    out = defaultdict(F)
    for sites, v in f.items():
        # The substitution commutes with permutations of the original sites.
        u = {(0,)*(3*(n+2)):v}
        for i, e in enumerate(sites):
            for l in range(3):
                for _ in range(e[l]):
                    u = multiply(u,delta(i,0) if not l else minor(i,l))
        for _ in range(m-sum(map(sum,sites))):
            u = multiply(u,delta(n,0))
        for w, c in u.items():
            bulk = tuple(w[j:j+3] for j in range(0,3*n,3))
            for A, v1 in split(w[-6:-3],r,a):
                for B, v2 in split(w[-3:],r,a):
                    out[tuple(sorted(bulk+A+B))] += c*v1*v2
    return clean(out)


def raising(f, s, t):
    ans = defaultdict(F)
    for v, c in f.items():
        for i, trip in enumerate(v):
            if trip[s]:
                e = list(trip)
                e[s] -= 1
                if t is not None:
                    e[t] += 1
                u = tuple(sorted(v[:i]+(tuple(e),)+v[i+1:]))
                ans[u] += trip[s]*c
    return clean(ans)


def recover(v, d, tags):
    ans = defaultdict(F)
    for term, c in v.items():
        high = tuple(e for e in term if sum(e) > d)
        if high == tuple((t,0,0) for t in tags):
            ans[tuple(e for e in term if sum(e)<=d)] += c
    return clean(ans)


def scalar(tags, r, a):
    M = sum(tags)
    total = F()
    for u in set(permutations(tags)):
        i = sum(u[:r])
        total += F((-1)**(M-i)*comb(M,i)*prod(comb(a,x) for x in u),
                   comb(r*a,i)*comb(r*a,M-i))
    return total


def tags(M, r):
    l, q = divmod(M//2, 2*r)
    return (2*l,)*(2*r-q)+(2*l+2,)*q


def check(cases):
    polynomials = coefficients = terms = mixed = 0
    for n,r,a,d,m in cases:
        vectors = list(combinations_with_replacement(
            [(i,j,0) for i in range(d+1) for j in range(d+1-i)], n))
        examples = [{v:1} for v in vectors if sum(e[1] for e in v) <= 2]
        if n>=2 and d>=2:
            for b in range(d-1):
                # x1^(1+b) (y1 z2 - z1 y2)
                base = ((0,0,0),)*(n-2)
                examples.append({tuple(sorted(base+((1+b,1,0),(0,0,1)))):1,
                                 tuple(sorted(base+((1+b,0,1),(0,1,0)))):-1})
        for f in examples:
            v = next(iter(f))
            u,p = sum(e[0] for e in v),sum(e[1]+e[2] for e in v)
            M = m-u
            if M%2 or M<p or tags(M,r)[0]<=d or tags(M,r)[-1]>a:
                continue
            assert r*a>=m
            output = lift(f,m,r,a)
            assert output and all(sum(w)<=a for term in output for w in term)
            assert all(sum(e[0] for e in term)==m for term in output)
            for i,j in [(0,None),(1,None),(2,None),(1,0),(2,0),(2,1)]:
                assert not raising(output,i,j)
            for size in range(2*r*(2*(d//2+1)),M+1,2):
                t = tags(size,r)
                extracted = recover(output,d,t)
                if size<M:
                    assert not extracted
                    mixed += 1
                else:
                    s = scalar(t,r,a)
                    assert s>0 and extracted == {w:c*s for w,c in f.items()}
                coefficients += 1
            polynomials += 1
            terms += len(output)
    print("Symmetric inputs lifted:",polynomials)
    print("Nonzero averaged monomials:",terms)
    print("Translations, shears and Y raising operators checked:",6*polynomials)
    print("Recovery coefficients:",coefficients,"including smaller marker sums:",mixed)
    for r,a,m in [(1,5,5),(2,5,9),(2,8,13)]:
        assert not lift({((0,0,0),):1},m,r,a)
    print("Odd-power cancellations:",3)


if __name__ == "__main__":
    check([(3,1,8,1,8),(3,1,8,1,7),(3,2,5,1,10),
           (2,1,12,2,12),(2,1,12,2,11),(2,2,10,2,20),
           (2,2,10,2,19),(2,1,16,3,16)])
