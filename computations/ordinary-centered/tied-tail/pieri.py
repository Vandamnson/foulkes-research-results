"""Check multiplicities in the determinant decomposition by both Pieri counts."""
from collections import Counter
from functools import cache
from math import comb


@cache
def parts(total, cap, length):
    if total == 0:
        return ((),)
    return tuple((r,)+t for r in range(1, min(total, cap)+1) if length
                 for t in parts(total-r, r, length-1))


def paired(p, b):
    for nu in parts(p, p, b//2):
        yield tuple(x for r in nu for x in (r, r)) + (0,)*(b-2*len(nu))


def strips(mu, size):
    if not mu:
        if not size:
            yield ()
        return
    x = mu[0]
    k = mu.count(x)
    rest = len(mu)-k
    for i in range(max(0, size-rest), min(k, size)+1):
        for tail in strips(mu[k:], size-i):
            yield (x+1,)*i + (x,)*(k-i) + tail


@cache
def fillings(b, j, p):
    return Counter(v for mu in paired(p, b) for v in strips(mu, j))


def check(b):
    s = (b-1)//2
    cases = largest = special = mixed = 0
    for j in range(1, b-2):
        k = b-1-j
        for p in range(k+1):
            lhs = Counter({tuple(x-1 for x in v): a
                           for v, a in fillings(b, j, p).items() if v[-1]})
            rhs = Counter()
            for m in range((j-1)//2+1):
                d = j-2*m-1
                h = p-s+m
                if h < 0:
                    continue
                rhs.update(fillings(b, d, h))
                assert 2*h+d < b-2*m-1
                if j >= 3 and k >= 3:
                    ell = k-p
                    assert b-2*h-d == j+2+2*ell
                    assert comb(b-2*h-d, 3) > ell
                    if d == 0:
                        assert m*(s-m-1) > 0
                        special += 1
            assert lhs == rhs, (b, j, p)
            if k == 2 and p <= 1:
                assert not lhs
            if k == 3 and b in (7, 9):
                if p == 3:
                    assert set(lhs) == {(1, 1)+(0,)*(b-2)}
                elif p == 2:
                    assert set(lhs) == {(0,)*b}
                else:
                    assert not lhs
            cases += 1
            largest = max([largest]+list(lhs.values()))
            mixed += sum(c >= 2 for c in lhs.values())
    print(b, cases, largest, mixed, special, flush=True)
    fillings.cache_clear()


print("b cases largest-multiplicity repeated-labels scalar-terms")
for b in range(7, 20, 2):
    check(b)
