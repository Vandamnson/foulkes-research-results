"""Exact polynomial checks of the two alternating operators in Section 7.

The common factor exp(-W) is implicit throughout, so differentiation in W
acts as multiplication by -1. Exponents represent the variables X,Y,Z.
"""
from collections import Counter


def linear(*terms):
    out = Counter()
    for c, P in terms:
        for u, a in P.items():
            out[u] += c*a
    return {k: v for k, v in out.items() if v}


def shift(u, i, step):
    return tuple(e+step*(j == i) for j, e in enumerate(u))


def eplus(P, i, k):
    return linear((1, {m: a*(k+m[i]) for m, a in P.items()}),
                  (1, {shift(m, i, 1): a for m, a in P.items()}))


def d(P, i):
    if i == 3:
        return linear((-1, P))
    return {shift(m, i, -1): m[i]*a for m, a in P.items() if m[i]}


def alternating(P, ops):
    for i, j in ops:
        P = linear((1, d(P, i)), (-1, d(P, j)))
    return P


one, X, Y, Z = [{m: 1} for m in [(0, 0, 0), (1, 0, 0),
                                 (0, 1, 0), (0, 0, 1)]]
for k in (4, 6, 8):
    for c0, c1 in [(1, 0), (0, 1)]:
        B = linear((c0+c1, one), (c1, X), (c1, Y), (-c1, Z))
        psi = eplus(eplus(eplus(B, 2, 1), 1, k), 0, k+1)
        dz = alternating(psi, [(2, 3), (2, 1), (2, 0)])
        if c0:
            assert dz == linear((1-2*k, one), (1, Z), (-1, X), (-1, Y))
        result = alternating(dz, [(3, 0), (1, 3), (0, 1)])
        assert result == linear((-4*c1, X), (4*c1, Y), (-4*c1, one))
    print('k', k, 'constant contribution and both alternating derivatives verified')


def connectivity(b):
    # Vertices of the coefficient comparison after the two exceptions.
    shapes = {(p, q, b-p-q) for q in range(2, b//2+1)
              for p in range(2, q+1) if b-p-q >= q and p+q >= 6}
    neighbors = {v: set() for v in shapes}
    # Coefficients J_(i,d) with p=4+i >= 5, d >= 2 and p+d >= 10.
    # Each included equation is connected to the middle by the vanishing
    # L differences and antisymmetry, checked here in increasing d order.
    for total in range(10, b-1):
        t = b-1-total
        if t < 2:
            continue
        for m in range(total//2, 1, -1):
            p = total-m
            if (m == 2 and t <= 3) or (m == 3 and t == 2):
                continue
            for d in range(m, (total+1)//2):
                assert total-d >= 6 and not (d == 2 and t <= 3 or d == 3 and t == 2)
            v, w = tuple(sorted((p+1, m, t))), tuple(sorted((p, m+1, t)))
            assert v in shapes and w in shapes
            neighbors[v].add(w)
            neighbors[w].add(v)
    stack = [(2, 4, b-6)]
    seen = set()
    while stack:
        w = stack.pop()
        if w not in seen:
            seen.add(w)
            stack.extend(neighbors[w]-seen)
    assert seen == shapes
    return len(seen)


print('support-three shapes connected over even b=30..150:',
      sum(connectivity(b) for b in range(30, 151, 2)))
