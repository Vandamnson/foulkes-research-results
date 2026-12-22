"""Split off sites using Z, then straighten the shifted weights of X and Y."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
from sys import path
path.insert(0, str(Path(__file__).resolve().parents[1]/"deficit-strips"))
from levels import alternant, series
assert __debug__


def straighten(p):
    shifted = [x-i for i, x in enumerate(p)]
    if len(set(shifted)) < len(p):
        return (), 0
    sign = (-1)**sum(j > x for i, x in enumerate(shifted) for j in shifted[i+1:])
    shape = tuple(x+i for i, x in enumerate(sorted(shifted, reverse=True)))
    return shape, (sign if min(shape, default=0) >= 0 else 0)


def split(n, f, c, s, h, hi):
    u = h[c:s]
    y = tuple(n-2-x for x in h[:c][::-1])
    w = h[s:]
    r, t, d = len(u), sum(w), len(h)
    # Multisets or subsets of the colors in the groups using Z, followed
    # by the three crossing factors. Store scalar level, number of extra
    # sites and the three crossing degrees separately.
    data = Counter({((0,)*d, 0, 0, (0, 0, 0)): 1})

    def apply(vec, level, kind, repeat):
        nxt = Counter()
        for (weights, b, k, counts), coeff in data.items():
            bound = (t-sum(weights[s:]))//sum(vec[s:])
            for i in range(1+(bound if repeat else min(1, bound))):
                x = tuple(a+i*z for a, z in zip(weights, vec))
                q = b+i*level
                tags = tuple(v+i*(j == kind) for j, v in enumerate(counts))
                nxt[x, q, k+i*(kind == -1), tags] += coeff
        return nxt

    for vec in product(range(2), repeat=d):
        if sum(vec[s:]) == 0 or sum(vec[s:]) > t:
            continue
        j = sum(vec[r:s])
        for level in range(f-c+1+2*j-sum(vec)):
            data = apply(vec, level, -1, (c+sum(vec)) % 2 == 0)
    for z in range(s, d):
        for level in (0, -1):
            data = apply(tuple(int(i == z) for i in range(d)), level, 0, True)
        for a in range(s):
            vec = tuple(int(i == z)+(1 if a >= r else -1)*(i == a) for i in range(d))
            data = apply(vec, 0, 1 if a < r else 2, False)

    # Multiplication by the small character followed by ordinary Schur
    # extraction, expressed as a nonnegative sum of shifted label tests.
    want = {tuple(i+j for i, j in zip(w, p)): sign for p, sign in alternant(len(w))}
    out = Counter()
    for (weights, b, k, tags), coeff in data.items():
        if weights[s:] not in want:
            continue
        a, sa = straighten(tuple(i-j for i, j in zip(u, weights[:r])))
        g, sg = straighten(tuple(i-j for i, j in zip(y, weights[r:s])))
        if sa*sg:
            out[a, g, b, k, tags] += want[weights[s:]]*coeff*sa*sg
    assert min(out.values()) >= 0

    @cache
    def kernel(k):
        return series(n-k, f, c, r, c, hi+sum(u)+2*t)

    full = series(n, f, c, d-c, c, hi-c+sum(h[c:]))
    seen = [0, 0, 0]
    totals = []
    for B in range(d, hi+1):
        val = signed = 0
        for (a, g, b, k, tags), factor in out.items():
            if not factor or B-b-c+sum(a) < 0:
                continue
            term = factor*kernel(k)(a, g, B-b)
            val += (-1)**sum(tags)*term
            if sum(tags):
                signed += term
                for i in range(3):
                    seen[i] += bool(tags[i] and term)
        assert val == full(h[c:], y, B)
        totals.append((val, signed))
    return totals, sum(v > 0 for v in out.values()), seen


if __name__ == "__main__":
    for a, c, s, h in [(9, 0, 2, (6, 4, 1, 1)), (8, 1, 3, (5, 3, 2, 1)),
                       (9, 2, 3, (6, 5, 3, 1)), (8, 1, 2, (5, 3, 2)),
                       (8, 2, 2, (6, 5, 1, 1)), (8, 0, 2, (5, 4, 2, 1))]:
        b = a+1
        hi = min(24, (a*b-sum(h))//2)
        x, i, seen1 = split(a, b, c, s, h, hi)
        y, j, seen2 = split(b, a, c, s, h, hi)
        assert all(new[0] >= old[0] >= 0 for old, new in zip(x, y))
        print("a c s heights", a, c, s, h, "per side", len(x), "terms", i+j,
              "crossings", [p+q for p, q in zip(seen1, seen2)],
              "at", hi, "S T", x[-1][0], y[-1][0], flush=True)
