"""Test (7)-(9) by full integer weight inversion and finite transposed alphabets."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import sys

assert __debug__
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import partitions, decompose, orbits


def sign(p):
    return (-1)**sum(u > v for i, u in enumerate(p) for v in p[i+1:])


def alternating(lens):
    for p, r in product(*[list(permutations(range(k))) for k in lens]):
        yield tuple(v-i for z in (p, r) for i, v in enumerate(z)), sign(p)*sign(r)


def box(k, i, j=None):
    return tuple(int(b == i or b == j) for b in range(k))


def series(n, f, c, u, cap, invert=()):
    # The transposed site types are indexed by subsets in both alphabets.
    # At most one site per binary weight for odd parity.
    k = c+u
    zero = (0,)*k
    data = Counter({(0, 0, zero): 1})
    for v in product((0, 1), repeat=k):
        m = f-c-sum(v[:u])+sum(v[u:])
        odd = (sum(v)+c) % 2
        for step in range(m+1):
            temp = data.copy()
            for (count, w, t), coeff in data.items():
                b = min((cap[i]-t[i] for i, x in enumerate(v) if x), default=n)
                for l in range(1, min(1 if odd else n, n-count, b)+1):
                    key = tuple(y+l*x for x, y in zip(v, t))
                    temp[count+l, w+step*l, key] += coeff
            data = temp
    out = Counter({(w, t):z for (s, w, t), z in data.items() if s == n})

    def apply(values):
        temp = Counter()
        for (w, t), coeff in out.items():
            if coeff:
                for shift, delta, mult in values:
                    key = tuple(x+y for x, y in zip(t, delta))
                    if all(x <= y for x, y in zip(key, cap)):
                        temp[w+shift, key] += coeff*mult
        return temp

    for i in range(u):
        for j in range(u, k):
            out = apply([(0, zero, 1), (0, box(k, i, j), -1)])
    for i in range(k):
        for w in (0, -1 if i < u else 1):
            if i in invert:
                # Exterior Laurent expansion of 1/(1+X) and 1/(1+X/x).
                terms = range(-n, 0)
            else:
                terms = range(cap[i]+1)
            out = apply([(w*l, tuple(l*x for x in box(k, i)), (-1)**(l % 2))
                         for l in terms])
    return out


def read(out, b, pos, neg):
    t = pos+neg
    ans = 0
    for delta, s in alternating((len(pos), len(neg))):
        key = tuple(x+y for x, y in zip(t, delta))
        if min(key, default=0) >= 0:
            ans += s*(out[b, key]-out[b-1, key])
    return ans


def labels(n, nu, c, u):
    pos = tuple(sum(v >= c+i for v in nu) for i in range(1, u+1))
    neg = tuple(n-2-sum(v >= c+1-i for v in nu) for i in range(1, c+1))
    return pos, neg


if __name__ == "__main__":
    counts = Counter()
    for n, f in ((3, 4), (4, 3), (4, 4), (4, 5), (5, 4), (5, 5), (6, 3)):
        # Independent calculation by ordinary multiset weights and Kostka inversion.
        direct = decompose(list(partitions(n*f, n)), lambda w: orbits(w, f, f)[n])
        for c, u in ((0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2),
                     (2, 0), (2, 1), (3, 0)):
            data = []
            for shape, value in direct.items():
                if len(shape) < 2:
                    continue
                A, B, *nu = shape
                if B < c or max(nu, default=0) > c+u:
                    continue
                pos, neg = labels(n, nu, c, u)
                data.append((pos, neg, B-c, value, A == B))
            cap = tuple(n-2+r-i-1 for r in (u, c) for i in range(r))
            tab = series(n, f, c, u, cap)
            for pos, neg, b, value, tie in data:
                actual = read(tab, b, pos, neg)
                assert actual == value, (n, f, c, u, pos, neg, b, actual, value)
                counts["coefficients"] += 1
                counts["positive"] += value > 0
                counts["tie"] += tie
                counts["mixed"] += bool(sum(pos) and sum(neg))
            if u == 1 and c <= 1:
                # In this case the site polynomial has positive degree at most n+c.
                # After contractions the two inverses are both expanded outside.
                tab = series(n, f, c, u, (n+c,)+cap[1:], (0,))
                for pos, neg, b, value, tie in data:
                    if b <= 0 or n*f-2*c-sum(pos)+sum(neg)-b <= 1:
                        continue
                    actual = read(tab, b, pos, neg)
                    assert actual == value, (n, f, c, pos, neg, b, actual, value)
                    counts["outer"] += 1
                    counts["outer positive"] += value > 0
    for key, val in counts.items():
        assert val
        print(key, val)
