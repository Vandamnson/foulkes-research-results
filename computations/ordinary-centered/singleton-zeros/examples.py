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
    s = weights((48, 32, 16), 2)
    t = weights((49, 48, 32, 16), 3)
    n = 0
    for b in range(28, 45, 2):
        a = b-1
        x, y = b-16, 12
        lam = (b+2,)*(b-4) + (b-10,18,0)
        assert len(lam) == a and sum(lam) == a*b
        mu = (b+2,x,y)
        nu = (b+2,)+mu
        S, T = s(mu), t(nu)
        assert S == 1 <= T
        print("b", b, "last three", lam[-3:], "S", S, "T", T)
        n += 1
    assert s((10,2,2)) == small(7,8,(10,)*4+(8,8),0)
    assert t((10,10,2,2)) == small(8,7,(10,)*4+(8,8),0)
    print("positive comparisons at the last-row threshold",n)


def family():
    for w in range(17,101):
        b = 7*w-6 if w%2 else 6*w+4
        r = 14 if w%2 else 13
        q = (b-3-r)//2
        lam = [b+w]*(q+r)+[b-w]*q
        lam[0] -= 30 if w%2 else w+10
        lam = sorted(lam,reverse=True)+[18,0]
        a = b-1
        assert len(lam) == a and sum(lam) == a*b and lam[0]-b == w
        assert lam == sorted(lam,reverse=True) and not any(x%2 for x in lam)
    print("even-part examples at the two boundaries", 100-17+1)


run()
family()
