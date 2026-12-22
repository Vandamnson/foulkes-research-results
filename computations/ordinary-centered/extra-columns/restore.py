"""Test (27) by direct characters on GL(2)^3 and the three Pieri operations."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import prod
assert __debug__

zero = (0,)*6
unit = Counter({zero: 1})
x, y, z = [tuple(tuple(int(i == j) for i in range(6)) for j in (h, h+1))
           for h in (0, 2, 4)]


def plus(p, q):
    return tuple(i+j for i, j in zip(p, q))


def negative(p):
    return tuple(-i for i in p)


dual = tuple(map(negative, x))
yz = tuple(plus(i, j) for i in y for j in z)
dual_z = tuple(plus(i, j) for i in dual for j in z)


def times(*chars):
    ans = unit
    for f in chars:
        out = Counter()
        for p, i in ans.items():
            for q, j in f.items():
                out[plus(p, q)] += i*j
        ans = out
    return ans


def power(space, n, sym=False):
    pairs = combinations_with_replacement if sym else combinations
    return Counter(tuple(map(sum, zip(zero, *w))) for w in pairs(space, n))


@cache
def schur(space, shape):
    # Horizontal strips by removing all copies of the final letter.
    if not space:
        return unit if not any(shape) else Counter()
    out = Counter()
    r = shape+(0,)*(len(space)+1-len(shape))
    assert len(r) == len(space)+1
    for psi in product(*(range(r[i+1], r[i]+1) for i in range(len(space)-1))):
        new = tuple((sum(r)-sum(psi))*v for v in space[-1])
        for w, mult in schur(space[:-1], psi).items():
            out[plus(w, new)] += mult
    return out


@cache
def pieri(space, shape, steps, change):
    if steps == 0:
        return schur(space, shape)
    out = Counter()
    for i in range(len(shape)):
        t = shape[:i]+(shape[i]+change,)+shape[i+1:]
        if min(t) >= 0 and tuple(sorted(t, reverse=True)) == t:
            out.update(pieri(space, t, steps-1, change))
    return out


def spectrum(poly):
    # Extract dominant weights after multiplying by the three alternants.
    new = poly
    for e, f in [x, y, z]:
        shift = plus(f, negative(e))
        changed = Counter(new)
        for wt, m in new.items():
            changed[plus(wt, shift)] -= m
        new = changed
    out = {wt: m for wt, m in new.items()
           if m and all(wt[i] >= wt[i+1] for i in [0, 2, 4])}
    assert min(out.values()) > 0
    assert all(min(wt) >= 0 for wt in out)
    assert sum(m*prod(wt[i]-wt[i+1]+1 for i in [0, 2, 4])
               for wt, m in out.items()) == sum(poly.values())
    return out


def test(a, b, c):
    base = times(schur(x, a), schur(z, b), schur(yz, c))
    stats = Counter()
    for i, j, v, w in product(range(5), repeat=4):
        n = i+j+v+w
        if n > 4:
            continue
        actual = times(base, power(z, i, True), power(z, j, True),
                       power(dual_z, v), power(yz, w))
        # Direct tensor powers versus paths, before extracting any labels.
        tensor = times(base, *(Counter(z),)*(n-w), *(Counter(dual),)*v,
                       *(Counter(yz),)*w)
        paths = times(pieri(x, a, v, -1), pieri(z, b, n-w, 1), pieri(yz, c, w, 1))
        assert tensor == paths
        need, have = spectrum(actual), spectrum(paths)
        assert all(m <= have.get(t, 0) for t, m in need.items())
        stats["degrees"] += 1
        stats["labels"] += len(have)
        stats["strict"] += sum(m > need.get(t, 0) for t, m in have.items())
        stats["repeated"] += sum(m > 1 for m in have.values())
        stats["with dual"] += (v > 0)*len(have)
    print("X Z YZ", a, b, c, dict(stats), flush=True)


if __name__ == "__main__":
    for data in [((4, 4), (0, 0), (0,)*4), ((6, 4), (2, 0), (2, 1, 0, 0)),
                 ((5, 5), (2, 1), (2, 2, 1, 0)), ((8, 6), (3, 3), (3, 2, 1, 0))]:
        test(*data)
