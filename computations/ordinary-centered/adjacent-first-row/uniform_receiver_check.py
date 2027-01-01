"""Finite integer tests for the adjacent receiver argument.

No dependencies outside the standard library. These examples test the
operators and arithmetic. They do not give an onset for the theorem.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod
from random import Random

PRIME = 1_000_003
rng = Random(20270101)


def add(total, part, factor=1):
    for word, value in part.items():
        total[word] += factor*value


def clean(poly):
    return {w: v for w, v in poly.items() if v}


def derivative(poly, i):
    out = {}
    for w, v in poly.items():
        if w[i]:
            t = list(w)
            t[i] -= 1
            out[tuple(t)] = v*w[i]
    return out


def move(poly, source, target):
    """Transfer any of two row letters between two sites."""
    out = defaultdict(int)
    for j in (0, 1):
        for t, v in derivative(poly, 2*source+j).items():
            w = list(t)
            w[2*target+j] += 1
            out[tuple(w)] += v
    return clean(out)


def ip(poly, other):
    return sum(v*other.get(w, 0)*prod(map(factorial, w)) for w, v in poly.items())


def sq(poly):
    return ip(poly, poly)


def quadratic(poly, k, reverse=False):
    out = defaultdict(int)
    for i in range(k):
        source, target = (k, i) if reverse else (i, k)
        add(out, move(move(poly, source, target), source, target))
    return clean(out)



def moment_test(f, k, n, ell, exterior=False):
    v = [move(f, k, i) for i in range(k)]
    u = sum(map(sq, v))
    gram = mixed = diagonal = trace = 0
    for i, j in product(range(k), repeat=2):
        gram += ip(v[j], move(v[i], i, j))
        mixed += ip(v[j], move(v[i], j, i))
        hij = defaultdict(int, move(f, j, i))
        if i == j:
            add(hij, f, -ell)
            trace += ip(f, hij)
        diagonal += ip(move(f, i, j), hij)
        if i == j:
            diagonal -= ell*ip(f, hij)

    colnorm = pairing = 0
    for row in (0, 1):
        col = defaultdict(int)
        for i in range(k):
            add(col, derivative(v[i], 2*i+row))
        colnorm += sq(col)
        pairing += ip(derivative(f, 2*k+row), col)
    assert gram == colnorm and pairing == u
    assert gram*ell*sq(f) >= u*u
    comm = sq(quadratic(f, k)) - sq(quadratic(f, k, True))
    assert comm == 4*(mixed-(ell+1)*u) + 2*diagonal - 2*trace
    if exterior:
        assert mixed >= gram - 2*k*u
        lower = 2*(n-k*ell)**2-k*(2*k*k+2*n+ell*(2*k+ell+1)**2)
        assert k*comm >= lower*sq(f)
        if lower > 0:
            assert comm > 0
        return lower > 0
    return False



def random_poly(k, n, ell):
    f = defaultdict(int)
    for _ in range(6):
        w = [0]*(2*k+2)
        for _ in range(n):
            w[rng.randrange(2*k)] += 1
        w[-1] = rng.randrange(ell+1)
        w[-2] = ell-w[-1]
        f[tuple(w)] += rng.randrange(-3, 4)
    return clean(f)


def exterior_poly(k, n, ell):
    """Use sum of donor squares times a scalar or vector initial factor."""
    w = [0]*(2*k+2)
    w[0], w[-2], w[-1] = n % 2, ell//2, ell-ell//2
    f = {tuple(w): 1}
    for _ in range(n//2):
        h = defaultdict(int)
        for w, c in f.items():
            for i in range(k):
                u = list(w)
                u[2*i] += 2
                h[tuple(u)] += c
        f = h
    return f


def check_commutator():
    total = ext = strict = 0
    for k, n, ell in product((2, 3, 4), (2, 5, 8, 13, 19), (0, 1, 2, 4)):
        moment_test(random_poly(k, n, ell), k, n, ell)
        total += 1
        if k < 4 or n <= 8:
            strict += moment_test(exterior_poly(k, n, ell), k, n, ell, True)
            ext += 1
    print('commutator and column identity, random / exterior / positive lower bound:',
          total, ext, strict)
    assert strict



def add_column(basis, raw):
    v = {t: a % PRIME for t, a in raw.items() if a % PRIME}
    while v:
        i = min(v)
        if i not in basis:
            scale = pow(v[i], -1, PRIME)
            basis[i] = {t: x*scale % PRIME for t, x in v.items()}
            break
        c = v[i]
        for t, x in basis[i].items():
            w = (v.get(t, 0)-c*x) % PRIME
            if w:
                v[t] = w
            else:
                v.pop(t, None)


def two_groups(word, m):
    """Two separate 2-by-2 variable matrices applied at all m receivers."""
    poly = {(): {word: 1}}
    for start, receiver in product((0, 2), range(4, 4+m)):
        next_poly = defaultdict(lambda: defaultdict(int))
        for terms, f in poly.items():
            for i, j in ((start, start), (start, start+1), (start+1, start+1)):
                tag = tuple(sorted(terms + ((i, j),)))
                add(next_poly[tag], move(move(f, i, receiver), j, receiver),
                    1 + (i != j))
        poly = {tag: clean(f) for tag, f in next_poly.items()}
    return {(tag, w): v for tag, f in poly.items() for w, v in f.items()}



def check_groups(d, m):
    basis = {}
    count = 0
    for exponents in product(range(d+1), repeat=4):
        word = sum(((i, d-i) for i in exponents), ()) + (0, 0)*m
        vector = two_groups(word, m)
        for (tag, w) in vector:
            for i in range(4):
                assert sum(w[2*i:2*i+2]) == d-sum(t.count(i) for t in tag)
            for i in range(4, 4+m):
                assert sum(w[2*i:2*i+2]) == 4
        add_column(basis, vector)
        count += 1
    print('two groups, degree / receivers / columns / modular rank:',
          d, m, count, len(basis), flush=True)
    return count, len(basis)



def check_binomial():
    trials = 0
    for p, l in product((F(1, 11), F(2, 5), F(7, 8)), range(1, 31)):
        def weight(n, r):
            return comb(n, r)*p**r*(1-p)**(n-r)
        assert sum(weight(l,r) for r in range(l+1)) == 1
        # Squared amplitudes after annihilation in the first output.
        for r in range(l+1):
            assert (l-r)*weight(l,r) == l*(1-p)*weight(l-1,r)
            trials += 1
        for j in range(10):
            exact = sum((l-r)*(j-s+1)*weight(l,r)*weight(j,s)
                        for r, s in product(range(l+1), range(j+1)))
            assert exact-(1-p)**2*l*(j+1) == p*(1-p)*l
    print('binomial annihilation identities:', trials)


if __name__ == '__main__':
    check_commutator()
    for d, m in ((2, 1), (3, 2)):
        columns, rank = check_groups(d, m)
        assert columns == rank
    check_binomial()
