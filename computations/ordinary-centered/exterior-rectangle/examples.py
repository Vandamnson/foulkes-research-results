"""Exact mixed coefficient extraction with the X alphabet transposed."""
from functools import cache
from itertools import combinations, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"mixed-center"))
from mixed import mixed, direct, monomials


def subtract(weight, v, mult=1):
    out = tuple(sorted((a-mult*b for a, b in zip(weight, v)), reverse=True))
    if out[-1] >= 0:
        return out
    return None


@cache
def sites(t, r):
    for_v = []
    for s in range(r+1):
        for small in combinations(range(r), s):
            w = tuple(int(i in small) for i in range(r))
            for z in monomials(t-1+s, t):
                for_v.append((w, z, (-1)**(s+1)))
    return for_v


@cache
def raw(n, y, w):
    # Omega on the second alphabet changes each site of X degree s into
    # an exterior s-subset, with symmetric site powers when s is odd.
    assert sum(y)-sum(w) == n*(len(y)-1)
    t = len(y)
    G = (2, 6)[t-2]
    if n == 0:
        return int(sum(y) == 0)
    if sum(w) < n-G or w[0] > n:
        return 0
    total = 0
    for v, z, parity in sites(t, len(w)):
        limit = min([n]+[x//j for x, j in zip(y+w, z+v) if j])
        for k in range(1, limit+1):
            total += parity**(k-1)*raw(n-k, subtract(y, z, k), subtract(w, v, k))
    assert total >= 0 and total%n == 0
    return total//n


@cache
def factor(y, w, index=0):
    # Coefficients of product 1/(1+z_i w_l). Keep ordered amounts here.
    if index == len(y)*len(w):
        return ((y, w, 1),)
    i, l = divmod(index, len(w))
    terms = []
    for count in range(min(y[i], w[l])+1):
        a = y[:i]+(y[i]-count,)+y[i+1:]
        b = w[:l]+(w[l]-count,)+w[l+1:]
        for v, u, sign in factor(a, b, index+1):
            terms.append((v, u, (-1)**count*sign))
    return tuple(terms)


@cache
def twisted(n, y, w):
    # Only removals of up to L letters can contribute. The product of
    # reciprocal factors is expanded one letter pair at a time.
    cap = sum(w)-n+(2, 6)[len(y)-2]
    if cap < 0:
        return 0
    z = tuple(min(cap, x) for x in y)
    x = tuple(min(cap, v) for v in w)
    total = 0
    for a, b, sign in factor(z, x):
        if sum(x)-sum(b) <= cap:
            val = subtract(y, tuple(i-j for i, j in zip(z, a)))
            key = subtract(w, tuple(i-j for i, j in zip(x, b)))
            total += sign*raw(n, val, key)
    return total


def shifts(label):
    for prm in permutations(range(len(label))):
        w = tuple(sorted((v+prm[i]-i for i, v in enumerate(label)), reverse=True))
        if w[-1] >= 0:
            inversions = sum(x>y for i, x in enumerate(prm) for y in prm[i+1:])
            yield w, (-1)**inversions


def coefficient(n, y, w):
    return sum(s*t*twisted(n, v, z) for v, s in shifts(y) for z, t in shifts(w))


def check(b, delta, tau, compare=False):
    a, c = b-1, b+1
    alpha = tuple(sum(v>=i for v in tau) for i in range(1, tau[0]+1))
    assert len(alpha) <= a-2
    beta = tuple(c-i for i in reversed(delta))
    S = coefficient(a, beta, tau)
    T = coefficient(b, (c,)+beta, tau)
    assert 0 <= S <= T
    if compare:
        assert S == mixed(a, 1, -1, beta, alpha)
        assert T == mixed(b, 2, -1, (c,)+beta, alpha)
        lam = tuple(c+i for i in alpha)+(c,)*(a-2-len(alpha))+tuple(x for x in delta if x)
        assert S == direct(a, b, lam) and T == direct(b, a, lam)
    return S, T


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Turn on assertions")
    for tau in ((3, 0, 0), (2, 1, 0), (1, 1, 1)):
        for delta in ((6, 0), (5, 1), (4, 2), (3, 3)):
            check(6, delta, tau, True)
    print("12 comparisons with untransposed mixed and direct plethysm", flush=True)
    for m in (2, 3):
        h = 2*m-2
        tau = (h+3, h, h)
        S, T = check(6*m, (6, 0), tau)
        assert S == 1
        print("b", 6*m, "transpose", tau, "source", S, "target", T, flush=True)
