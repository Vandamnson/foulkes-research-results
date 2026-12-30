"""Evaluate the two sides of the adjoint identity independently, over the integers."""
from collections import defaultdict
from functools import cache
from itertools import combinations, permutations
from math import factorial as fac, prod
from fractions import Fraction


def parity(order):
    return (-1)**sum(x > y for i, x in enumerate(order) for y in order[i+1:])


def sign(a, b):
    neg = 0
    while a:
        bit = a & -a
        a -= bit
        neg += ((bit-1) & b).bit_count()
    return (-1)**neg


def add(results):
    out = defaultdict(int)
    for key, v in results:
        out[key] += v
    return {k: v for k, v in out.items() if v}


def dot(A, B, factorial=False):
    return sum(a*B.get(key, 0)*(prod(map(fac, key)) if factorial else 1)
               for key, a in A.items())


def mul(A, B):
    return add((tuple(a+b for a, b in zip(x, y)), u*v)
               for x, u in A.items() for y, v in B.items())


@cache
def minor(j, cols):
    # j by j matrix with all initial rows up to the length of cols.
    poly = {}
    for perm in permutations(cols):
        term = [0]*(j*j)
        for i, s in enumerate(perm):
            term[i*j+s] = 1
        poly[tuple(term)] = parity(perm)
    return poly


def partitions(x, length, cap):
    if x == 0:
        yield ()
    elif length:
        for i in range(min(x, cap), 0, -1):
            for p in partitions(x-i, length-1, i):
                yield (i,)+p


def columns(gam, j, c):
    heights = [sum(x >= i for x in gam) for i in range(1, gam[0]+1)]
    def rec(t, col_list, degrees):
        if t == len(heights):
            yield tuple(col_list), tuple(degrees)
            return
        for S in combinations(range(j), heights[t]):
            if t and heights[t] == heights[t-1] and S < col_list[-1]:
                continue
            if all(degrees[i] <= c for i in S):
                new = [x+int(i in S) for i, x in enumerate(degrees)]
                yield from rec(t+1, col_list+[S], new)
    yield from rec(0, [], [0]*j)


def highest(j, cols):
    u = {(0,)*(j*j): 1}
    for S in cols:
        u = mul(u, minor(j, S))
    return u


def shifted(j, c, ell, cols, degrees):
    # Each initial minor with shifted columns is the bordered minor divided by x_0.
    v = [0]*((j+1)**2)
    v[0] = ell-len(cols)
    assert v[0] >= 0
    for i, d in enumerate(degrees):
        v[i+1] = c+1-d
    u = {tuple(v): 1}
    for S in cols:
        u = mul(u, minor(j+1, (0,)+tuple(i+1 for i in S)))
    return u


@cache
def distribute(row):
    # Exterior coproduct of e_1 ^ ... ^ e_n among the labelled sites.
    n = sum(row)
    def rec(bits, r):
        if r == len(row)-1:
            yield (bits,), 1
        else:
            for ids in combinations((i for i in range(n) if bits >> i & 1), row[r]):
                first = sum(1 << i for i in ids)
                for rest, a in rec(bits ^ first, r+1):
                    yield (first,) + rest, a*sign(first, bits ^ first)
    return tuple(rec((1 << n)-1, 0))


@cache
def place_y(n, rows):
    # Polarize each row in its own initial set of indices, then regroup by site.
    if not rows:
        return {(0,)*n: 1}
    last = rows[-n:]
    before = rows[:-n]
    cross = (-1)**sum(a*b for i, a in enumerate(before)
                      for l, b in enumerate(last) if i % n > l)
    out = defaultdict(int)
    for sites, a in place_y(n, before).items():
        for pieces, d in distribute(last):
            if any(x & y for x, y in zip(sites, pieces)):
                continue
            key = tuple(x | y for x, y in zip(sites, pieces))
            out[key] += a*d*cross*prod(sign(x, y) for x, y in zip(sites, pieces))
    return {k: a for k, a in out.items() if a}


def odd_marker(f, j):
    # The factorials restore permutations within each row-site intersection.
    return add((v, a*w*prod(map(fac, term))) for term, a in f.items()
               for v, w in place_y(j, term).items())


def evaluate(P, j, ell, Q, R):
    # In the x-row, give each site a separate block of tags. The target tuple from Q
    # and the y-row assignments then determine all other x-indices uniquely.
    n = j+1
    total = 0
    full = (1 << ell)-1
    tags = tuple(((1 << r)-1) << (ell+sum(R[:i])) for i, r in enumerate(R))
    for term, a in P.items():
        x, y = term[:n], term[n:]
        if any(a < r for a, r in zip(x[1:], R)):
            continue
        cross = (-1)**sum(u*v for i, u in enumerate(x)
                          for r, v in enumerate(y) if i > r % n)
        scale = cross*a*prod(map(fac, term))
        for ysites, w in place_y(n, y).items():
            for old, d in Q.items():
                goal = (full,) + tuple(v | tags[i] for i, v in enumerate(old))
                if any((v & u) != u for v, u in zip(goal, ysites)):
                    continue
                xsites = [v ^ u for v, u in zip(goal, ysites)]
                if any(v.bit_count() != count for v, count in zip(xsites, x)):
                    continue
                seen, value = 0, scale*w*d
                for v, u in zip(xsites, ysites):
                    if v & seen:
                        break
                    value *= sign(seen, v)*sign(v, u)
                    seen |= v
                else:
                    assert seen == (1 << (ell+sum(R)))-1
                    total += value
    return total


def compare(j, s, total, ell):
    tests = nonzero = offsite = 0
    ratios = {}
    for gam in partitions(total, j, ell-1):
        trials = list(columns(gam, j, s-1))
        inputs = [(c, d) for c, d in trials if min(d) > 0 and max(d) < s]
        targets = [(shifted(j, s-1, ell, C, d), odd_marker(highest(j, C), j), d)
                   for C, d in inputs]
        for cols, deg in trials:
            P = shifted(j, s-1, ell, cols, deg)
            for adj, low, d in targets:
                external = tuple(s-i for i in d)
                literal = evaluate(P, j, ell, low, external)
                predicted = dot(P, adj, factorial=True)
                tests += 1
                if not predicted:
                    assert not literal
                    continue
                assert literal
                nonzero += 1
                offsite += int(deg != d)
                v = Fraction(literal, predicted)
                assert ratios.setdefault((gam, d), v) == v
    print(j, s, total, ell, len(ratios), tests, nonzero, offsite, flush=True)


if __name__ == "__main__":
    print("j s marker-degree large-size cases tests nonzero other-pattern")
    for tup in ((2, 3, 3, 7), (2, 4, 4, 8), (2, 5, 5, 9),
                (3, 3, 4, 7), (3, 3, 5, 7), (3, 4, 5, 9), (4, 3, 4, 8)):
        compare(*tup)
