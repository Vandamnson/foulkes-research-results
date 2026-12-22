"""Check incidence margins, strict transfers, replacement room and thresholds."""
from math import isqrt

assert __debug__


def prime_after(k):
    p = k + 1
    while any(p % i == 0 for i in range(2, isqrt(p) + 1)):
        p += 1
    return p


def lists(k, M):
    P, Q, W = (list(range(i*M, (i+1)*M)) for i in range(3))
    h = (k-1)//2
    return [P[:k-2*v] + Q[:2*v] if v <= h
            else Q[:k-2*(v-h)] + W[:2*(v-h)] for v in range(k)]


def check(k):
    M = prime_after(k) - 1
    n = 3*M
    assert n <= 5*k-5 and M % 2 == 0
    p = k+k%2
    q = p+4
    assert q-k in (4, 5) and p+q <= n
    assert min(4*k+2*r-3 for r in (k-1, k)) == 6*k-5
    rs = lists(k, M)
    counts = [0]*n
    seen = set()
    supports = [set() for _ in counts]
    for v, row in enumerate(rs):
        assert len(row) == len(set(row)) == k
        assert not set(row[-2:]) & seen
        seen.update(row)
        assert len(seen) == k+2*v
        j = k-1-v
        assert 2*j + len(seen) - 1 + 2 == 3*k-1 <= n
        for i, col in enumerate(row):
            if i < k-1:
                assert k-1-counts[col] > i
            else:
                assert counts[col] == 0
            counts[col] += 1
            supports[col].add(v)
    assert max(counts) <= k-1
    for first in range(0, n, M):
        block = supports[first:first+M]
        assert all(a >= b for a,b in zip(block, block[1:]))
        # Conjugate margins of the sorted row degrees force a unique pattern.
        degrees = sorted((sum(first <= i < first+M for i in row)
                          for row in rs), reverse=True)
        assert [sum(d > i for d in degrees) for i in range(M)] == [
            len(c) for c in block]
    for L in (0, 1, 2, k, 10*k+1):
        a = n+L
        b = a+k
        d = b-n-1
        t = n+1
        assert d+1 == L+k and d+1+n-k == a
        assert all(d-x >= 0 and (d-x)+(t-k+x) == a
                   for x in counts+([k] if L else []))
        assert b-p-q >= max(k,b-t)
        if b % 2 == 0:
            assert (b-p-q) % 2 == 0
    if k <= 25:
        print(f"k={k:2} p={M+1:2} 3M={n:2} 5k-5={5*k-5:3} spare={5*k-5-n:2}")
    return k*k


if __name__ == "__main__":
    print("explicit prime bounds through 25")
    total = sum(check(k) for k in range(4, 301))
    print(f"k=4..300, {total} donor positions, five common set sizes each")
