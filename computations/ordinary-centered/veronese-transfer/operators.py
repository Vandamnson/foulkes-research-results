"""Exact divided powers in monomial brackets. Only the Python standard library."""
from collections import Counter
from functools import cache
from itertools import product
from math import comb, factorial, gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"polarized-quotient"))
from singleton import apply, joint, operators, vectors


@cache
def compositions(d, n):
    if n == 1:
        return ((d,),)
    return tuple((j,)+w for j in range(d+1) for w in compositions(d-j, n-1))


def insert(t, key):
    # A_t / t in the paper. The donor falling factorial is kept.
    donor, slots = key
    out = Counter()
    for v in compositions(t, len(donor)):
        if any(s > a for s, a in zip(v, donor)):
            continue
        w = tuple(a-s for a, s in zip(donor, v))
        coeff = factorial(t-1)
        for a, s in zip(donor, v):
            coeff *= comb(a, s)
        out[w, tuple(sorted(slots+(v,)))] += coeff
    return out


def canonical(col):
    return {k:v for k,v in col.items() if v}


def change(poly, col):
    result = Counter()
    for mon, coeff in poly.items():
        y = col
        for t in mon:
            y = apply(lambda key: insert(t,key),y)
        for key, mult in y.items():
            result[key] += coeff*mult
    return canonical(result)


def multiply(x, y):
    out = Counter()
    for a,b in product(x,y):
        out[tuple(sorted(a+b))] += x[a]*y[b]
    return canonical(out)


def power(x, n):
    y = {():1}
    for _ in range(n):
        y = multiply(x, y)
    return y


def pair(k):
    assert k >= 6 and not k%2
    F = Counter()
    for j in range(k-1):
        F[tuple(sorted((j+1,k-j-1)))] += (-1)**j*comb(k-2,j)
    G = Counter()
    # Symmetrize (2X-Y-Z)^(k-3) in the slot algebra.
    for u,v,w in compositions(k-3,3):
        G[tuple(sorted((u+1,v+1,w+1)))] += (
            2**u*(-1)**(v+w)*comb(k-3,u)*comb(v+w,w))
    def primitive(values):
        g = gcd(*values.values())
        return {x:b//g for x,b in values.items() if b}
    return primitive(F),primitive(G)


def derivative(poly):
    out = Counter()
    for word, coeff in poly.items():
        for j, t in enumerate(word):
            if t > 1:
                out[tuple(sorted(word[:j]+(t-1,)+word[j+1:]))] += coeff*(t-1)
    return canonical(out)


def rank(cols):
    # Fraction-free reduction without storing relations.
    pivots = {}
    for col in cols:
        row = canonical(col)
        while row:
            key = min(row)
            if key not in pivots:
                pivots[key] = row
                break
            other = pivots[key]
            a,b = other[key],row[key]
            row = {u:v for u in row.keys()|other.keys()
                   if (v:=a*row.get(u,0)-b*other.get(u,0))}
            if row:
                divisor = gcd(*row.values())
                row = {u:v//divisor for u,v in row.items()}
    return len(pivots)
