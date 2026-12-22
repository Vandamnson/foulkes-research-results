"""Test the two stages 4 -> 2+2 -> 1+1 with repeated destination labels."""
from collections import Counter
from functools import cache
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"alternating-columns"))
from alternating import dim, partitions, interlace
from grouping import schur, times
assert __debug__


def conjugate(mu):
    return tuple(sum(x > i for x in mu) for i in range(mu[0])) if mu else ()


@cache
def hor(mu, d):
    if d < 0:
        return ()
    if d == 1:
        return tuple(mu[:i]+(x+1,)+mu[i+1:] for i, x in enumerate(mu+(0,))
                     if i == 0 or mu[i-1] > x)
    out = []
    for t in partitions(sum(mu)+d, len(mu)+1):
        if mu in interlace(t):
            out.append(t)
    return out


@cache
def path(mu, sizes):
    if not sizes:
        return Counter({mu: 1})
    out = Counter()
    for t in hor(mu, sizes[0]):
        out.update(path(t, sizes[1:]))
    return out


@cache
def lr(mu, a):
    # Jacobi-Trudi in the second factor, followed by horizontal Pieri.
    ans = Counter()
    for p in permutations(range(len(a))):
        d = tuple(x+j-i for i, (x, j) in enumerate(zip(a, p)))
        if min(d, default=0) < 0:
            continue
        s = (-1)**sum(t > v for i, v in enumerate(p) for t in p[:i])
        for t, m in path(mu, tuple(sorted(d))).items():
            ans[t] += s*m
    assert all(x >= 0 for x in ans.values())
    for t in +ans:
        for j in range(1, len(t)):
            assert sum(t[j:]) >= sum(mu[j:])+sum(a[j:])
    return +ans


@cache
def split(mu, v, J):
    # Sign for two blocks pairs a diagram with its transpose.
    cases = [Counter(), Counter()]
    for a in partitions(v, v):
        b = conjugate(a)
        bad = int(2*sum(a[J:]+b[J:]) >= v)
        for t, m in lr(mu, a).items():
            for u, n in lr(t, b).items():
                assert sum(u[J:]) >= sum(mu[J:])+sum(a[J:])+sum(b[J:])
                cases[bad][u] += m*n
    for u, m in (cases[0]+cases[1]).items():
        assert m <= path(mu, (1,)*(2*v))[u]
    return cases


@cache
def finish(columns, J):
    current = Counter({(): 1})
    for v in columns:
        if v > J*J:
            return Counter()
        new = Counter()
        for mu, m in current.items():
            good, bad = split(mu, v, J)
            assert not any(len(a) <= J for a in bad)
            for a, n in good.items():
                if len(a) <= J:
                    new[a] += n*m
        current = new
    for t, m in current.items():
        assert m <= path((), (1,)*(2*sum(columns)))[t]
    return current


def char(mu, d):
    return schur(mu, tuple((k, 0) for k in range(d+1)))


def test(v, J):
    endpoints = bad_count = several = coeffs = positive = 0
    for mu in ((), (1,), (2,), (1, 1), (2, 1)):
        old = times(char((1,)*v, 4), char(mu, 2))
        new = Counter()
        for bad, middle in enumerate(split(mu, v, J)):
            for t, m in middle.items():
                cols = conjugate(t)
                remove = tuple(u for u in cols if u > J)
                rest = conjugate(tuple(u for u in cols if u <= J))
                V2 = sum(remove)
                assert 2*V2 >= bad*v
                assert 10000*bad*v <= 2*(v+10000*V2)
                for a, n in finish(remove, 2).items():
                    assert 2*sum(rest)+sum(a) == 4*v+2*sum(mu)
                    endpoints += 1
                    bad_count += bad
                    several += len(remove) >= 2
                    for key, val in times(char(rest, 2), char(a, 1)).items():
                        new[key] += m*n*val
        for i in range(2*v+sum(mu)+1):
            before = old.get((i, 0), 0)-old.get((i-1, 0), 0)
            after = new[i, 0]-new[i-1, 0]
            assert after >= before >= 0, (mu, v, i, after, before)
            positive += before > 0
            coeffs += 1
    print("v cutoff", v, J, "endpoints", endpoints, "complementary", bad_count,
          "several columns", several, "GL2 coefficients", coeffs, "positive", positive)


def branching():
    count = 0
    for m in range(6):
        for mu in partitions(m, m):
            for v in range(1, 7):
                direct = Counter()
                for t in partitions(v, v):
                    for a, n in lr(mu, t).items():
                        direct[a] += n*dim(t)
                assert direct == path(mu, (1,)*v)
                count += len(direct)
    print("path identities", count)


if __name__ == "__main__":
    branching()
    for J in (2, 3):
        for v in range(J+1, 6):
            test(v, J)
