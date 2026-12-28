"""Weyl extraction in two, three and four letters after complementing."""
from itertools import permutations, product
from math import prod
from pathlib import Path
from runpy import run_path

assert __debug__
small = run_path(str(Path(__file__).resolve().parents[1] /
                     "linear-output" / "characters.py"))["pleth"]


def weights(cap, d):
    # In the full symmetric algebra on degree d, the exponent vector
    # already fixes the number of factors. Use mixed-radix indexing.
    n = len(cap)
    strides = [prod(1 + x for x in cap[i+1:]) for i in range(n)]
    v = [0] * prod(c+1 for c in cap)
    v[0] = 1
    for m in product(range(d+1), repeat=n):
        if sum(m) != d:
            continue
        step = sum(u*s for u, s in zip(m, strides))
        indices = [range(u*s, (c+1)*s, s) for u, c, s in zip(m, cap, strides)]
        for loc in product(*indices):
            i = sum(loc)
            v[i] += v[i-step]

    def coeff(lam):
        assert len(lam) == n
        total = 0
        for p in permutations(range(n)):
            u = tuple(x + p[i] - i for i, x in enumerate(lam))
            if min(u) < 0:
                continue
            assert all(x <= c for x, c in zip(u, cap))
            sg = (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])
            total += sg*v[sum(x*s for x, s in zip(u, strides))]
        assert total >= 0
        return total
    return coeff


def run():
    s = weights((48, 28, 21), 2)
    t = weights((49, 48, 28, 21), 3)
    n = passed = 0
    for b in range(8, 45, 4):
        a = b-1
        y0 = (b-4)//2
        row = []
        for j in range(0, min(6, y0)+1, 2):
            x, y = y0+j, y0-j
            lam = (b+2,)*(a-3)+(b+2-y, b+2-x)
            assert len(lam) == a-1 and sum(lam) == a*b
            mu = (b+2, x, y)
            nu = (b+2,) + mu
            S, T = s(mu), t(nu)
            if b <= 8:
                assert S == small(a, b, lam, 0)
                assert T == small(b, a, lam, 0)
            assert S == 1 <= T
            n += 1
            inside = min(a, lam[-1]) >= 20
            passed += inside
            row.append((lam[-1], S, T, int(inside)))
        print("b", b, "penultimate, S, T, in (1)", row)
    assert passed > 0
    print("positive comparisons", n, "inside (1)", passed)


run()
