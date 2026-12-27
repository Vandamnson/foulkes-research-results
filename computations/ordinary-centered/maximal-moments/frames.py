"""Direct checks of the two anchors, transfers and the residual equation."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, prod
from random import Random
from coefficients import formal, profiles, word_as_input
from direct import compact, det, evaluate, literal
from ranks import probes

assert __debug__


def transfer_rank(p):
    # Multilinearize the two secondary coordinates. Use two distinct
    # letters, or zero or one, with all other letters of color 0.
    z = p.count(1)
    sizes = list(p[z:]) + ([z] if z else [])
    J = len(p)-z
    def canonical(nodes):
        return tuple(sorted(nodes[:J]))+nodes[J:]
    count = 0
    for b in range(3):
        pivot = {}
        inputs = set()
        for f in product(range(len(sizes)), repeat=b):
            if any(f.count(i) > d for i, d in enumerate(sizes)):
                continue
            nodes = tuple((0,)*(d-f.count(i))+tuple(h+1 for h in range(b)
                           if f[h] == i) for i, d in enumerate(sizes))
            key = tuple(tuple(sorted(nodes[k] for k in range(J) if sizes[k] == d))
                        for d in sorted(set(sizes[:J]))) + nodes[J:]
            if key in inputs:
                continue
            inputs.add(key)
            col = defaultdict(Q)
            for choice in product(*(set(x) for x in nodes)):
                rem = tuple((d, x[:x.index(c)]+x[x.index(c)+1:])
                            for d, x, c in zip(sizes, nodes, choice))
                # Coinvariants of permutations of equal higher degrees
                # identify with invariants by the averaging map over Q.
                tag = (tuple(sorted(choice)), canonical(rem))
                col[tag] += prod(x.count(c) for x, c in zip(nodes, choice))
            while col:
                i = min(col)
                if i not in pivot:
                    pivot[i] = {j: val/col[i] for j, val in col.items()}
                    break
                v = col[i]
                for j, w in pivot[i].items():
                    col[j] -= v*w
                    if not col[j]:
                        del col[j]
            else:
                raise AssertionError((p, b, nodes))
        assert len(inputs) == len(pivot)
        count += len(inputs)
    return count


def solve_rank(matrix):
    pivots = {}
    for row in matrix:
        while any(row):
            j = next(k for k, v in enumerate(row) if v)
            if j not in pivots:
                pivots[j] = [Q(x, row[j]) for x in row]
                break
            row = [x-row[j]*y for x, y in zip(row, pivots[j])]
    return len(pivots)


def samples(r):
    rng = Random(451+r)
    a = 2*r+1
    cols = [word_as_input(p) for p in profiles(r)]
    matrix = []
    for trial in range(len(cols)+1):
        n = min(4, a-2)
        rows, shift = probes(rng, n, 1, 0)
        matrix.append([formal.numeric(rows, shift, 0, c, r, a) for c in cols])
    rank = solve_rank(matrix)
    assert rank == len(cols), (r, rank, len(cols))
    print('scalar operator r', r, 'width', a, 'rank', rank)


def minors():
    # Compare compact moments with actual minor products on a simplex.
    rng = Random(12345)
    a, r = 7, 3
    m, d = a-2, a-1
    w = [[-1]*m+[1]]+[[int(j == k) for j in range(d)] for k in range(m)]
    count = 0
    for parts in formal.partitions(r):
        rows = [(v[:r], [], rng.randint(-7, 7)) for v in w]
        h = [l+3 for x, b, l in rows]
        for i in range(d):
            assert literal(w, h, i, 0, parts, r, 0) == evaluate(
                compact(rows, 3, i, 0, parts), a)
            count += 3
    print('minor coefficients', count)


def mul(p, q):
    f = [0]*(len(p)+len(q)-1)
    for j, x in enumerate(p):
        for k, y in enumerate(q):
            f[j+k] += x*y
    return f


def interpolate(vals):
    # Newton interpolation at the integers 0,...,2a.
    out = [Q(0)]*len(vals)
    base = [Q(1)]
    for j in range(len(vals)):
        for k, u in enumerate(base):
            out[k] += u*vals[0]
        vals = [v-u for u, v in zip(vals, vals[1:])]
        base = [u/(j+1) for u in mul(base, [-j, 1])]
    return out


def H(data, col):
    return prod(sum(prod(v[l] for l in x) for v in data) for x, _, _ in col)


def two_heads(a, r, rng):
    K, h = (a-r)//2, (r-1)//2
    m = a-2
    # x +/- t*z uses twice the difference direction in the text.
    x = [1]+[0]*m
    z = [rng.randint(-4, 4) for l in x]
    while True:
        tails = [[rng.randint(-3, 3) for l in x] for i in range(m)]
        C = [v[1:] for v in tails]
        D = det(C)
        if D:
            break
    data = []
    for s, v in enumerate(C):
        E = det(C[:s]+[z[1:]]+C[s+1:])
        data.append([2*E*u for u in v])
    cols = [word_as_input(p) for p in profiles(r)]
    cols += [tuple(((i % 2,)*d, (), d) for i, d in enumerate(p))
             for p in [(r-1, 1), (2, 1, r-3)] if min(p) > 0]
    tables = [[] for c in cols]
    for t in range(2*a+1):
        v = [[l+sign*t*u for l, u in zip(x, z)] for sign in (1, -1)]+tails
        q = []
        for i, y in enumerate(v):
            minor = (-1)**i*det(v[:i]+v[i+1:])
            q.append([minor*u for u in y])
        assert all(sum(y) == 0 for y in zip(*q))
        values = [0]*len(cols)
        for i, u in enumerate(q):
            for j, w in enumerate(q):
                if i == j:
                    continue
                scale = u[0]**(K-h)*w[0]**(K-r+h)
                for k, col in enumerate(cols):
                    p = [scale]
                    for block, _, _ in col:
                        accum = [0]*(1+len(block))
                        for s, y in enumerate(q):
                            if s in (i, j):
                                continue
                            g = [1]
                            for l in block:
                                g = mul(g, [w[0]*y[l+1]-w[l+1]*y[0],
                                            u[0]*y[l+1]-u[l+1]*y[0]])
                            accum = [g0+g1 for g0, g1 in zip(accum, g)]
                        p = mul(p, accum)
                    values[k] += p[h]
        for row, val in zip(tables, values):
            row.append(val)
    nonzero = 0
    for col, row in zip(cols, tables):
        vals = interpolate(row)
        assert not any(vals[:r])
        expected = 2*(-1)**(K+r)*comb(r, h)*D**(2*K)*H(data, col)
        assert vals[r] == expected
        nonzero += int(bool(expected))
    assert nonzero
    print('two anchors r', r, 'width', a, 'columns', len(cols), 'nonzero', nonzero)


@cache
def at_most(n, k):
    if n == 0:
        return 1
    if k <= 0 or n < 0:
        return 0
    return at_most(n, k-1)+at_most(n-k, k)


def ranks(a):
    k0 = (a+4)//4
    grades = [at_most(a-2*k, k) for k in range(1, (a+1)//2)]
    assert sum(grades) == at_most(a, a)-at_most(a-1, a-1)
    print('a', a, 'onset k', k0, 'lower bound', k0-1+sum(grades[k0-1:]),
          'source', sum(grades))


if __name__ == '__main__':
    for r in (3, 5, 7, 9, 11, 13):
        print('transfer r', r, 'columns', sum(transfer_rank(p) for p in profiles(r)))
    minors()
    for r in (3, 5, 7):
        samples(r)
    rng = Random(217)
    for r in (3, 5):
        two_heads(2*r+3, r, rng)
    for a in (7, 9, 11, 17, 25, 41, 101):
        ranks(a)
