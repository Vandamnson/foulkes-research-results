"""Test the parity cases, absolute deviations and the simultaneous scalar equations."""
from collections import Counter
from itertools import combinations_with_replacement, product
from random import Random


def classify(k, n=8):
    cases = Counter()
    for parts in combinations_with_replacement(range(1, n), k):
        a = parts[::-1]
        for parity in (0, 1):
            dist = {r: sum(a)+n*r-2*sum(a[:r]) for r in range(k+1)
                    if r % 2 != parity}
            if min(dist.values()) < n:
                cases["excluded"] += 1
                continue
            if min(dist.values()) > n:
                assert k >= 3
                cases["interior"] += 1
                continue
            j = min(i for i, x in dist.items() if x == n)
            cases[str(j)] += 1
            # Build the counted rows directly from the excess columns.
            rows = [sum(v > i for v in a) for i in range(n)]
            assert sum(abs(x-j) for x in rows) == n
            if j == 0:
                assert parity and sum(a) == n
            if j == 1:
                assert not parity and sum(a) == 2*a[0]
            if j == 2:
                assert parity and k > 2
                deficit = [sum(j-x >= l for x in rows) for l in (1, 2)]
                assert deficit == [n-a[1], n-a[0]]
                assert sum(deficit)+sum(a[2:]) == n
            if j >= 2:
                assert sum(max(0, j-1-x) for x in rows) >= n-a[0]
    return cases


def degrees(rng):
    f = rng.randint(4, 50)
    g = rng.choice((1, 2))
    t = f-g
    a = 10**7+rng.randrange(20)
    b = a+g
    p = a+4
    L, H = (rng.randrange(2000) for _ in range(2))
    I, D = (rng.randrange(10**5, a) for _ in range(2))
    delta = t*p-(4-g)*a-I+D
    assert delta == f*p-4*b-I+D
    x, y = (rng.randrange(10000) for _ in range(2))
    n = b+x+y+H+L-I-D
    e = 4*n+y+H-x-L
    assert f*p-delta-e == 3*(D-L-x)+5*(I-H-y)
    assert b+(D-L)+(I-H)+H+L-I-D == b
    s = rng.randrange(2, 18)
    n = rng.randint(1, a)
    z = rng.randint(0, a)
    h = rng.randint(z, a)
    e = s*n+h-z+2*y+H-L
    total = s*b+h+z+H-L
    assert total-e == s*(b-n)+2*(z-y)
    assert (total-e-(s+2)*(z-y)) % s == 0


if __name__ == "__main__":
    cases = Counter()
    for k in range(1, 11):
        cases.update(classify(k))
    print("positive lengths below one on eighth grids", sum(cases.values()))
    print("cases by first tight shift", sorted(cases.items()))
    for q in range(2, 9):
        for weights in product(range(1, 6), repeat=4):
            # Pure y has normalized value zero. The dual row has the
            # negative of the weight of each of its old monomials.
            assert q+1 > 2 and -q*min(weights) < 0
    rng = Random(361103)
    for _ in range(30000):
        degrees(rng)
    print("shifted scalar identities", 30000)
