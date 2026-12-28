"""Check the centered summation, including the two truncation conventions."""
import sys
from functools import cache
from collections import Counter
sys.path.insert(0, "../common-roots")
from cluster import G, add, mul
from full import clean


@cache
def C(n, j):
    if j < 0:
        return ()
    if n < 0:
        return tuple((-1)**j*t for t in G(-n-1, j))
    return G(n-j, j)


def coefficient(k, R, c, s):
    f = ()
    for h in range(min(k, s)+1):
        v = mul(C(R+k-h, k-h), C(c+1-h, s-h))
        f = add(f, mul(v, C(R+c+2-s, h)), (-1)**(s-h))
    v = mul(C(c+1-k, s), C(R-s+k, k))
    assert not clean(add(f, v, -(-1)**s)), (k, R, c, s)
    return clean(f)


@cache
def columns(k, R, c, r):
    if R < 0:
        return ()
    if not r:
        return G(k, R)
    f = ()
    for h in range(1, min(k, r)+1):
        f = add(f, mul(G(R, k-h), columns(h, R+c+2-2*h, c, r-h)))
    return clean(f)


def main():
    counts = Counter()
    for c in range(1, 9):
        for k in range(13):
            for R in range(c+6):
                # Check (9) even beyond the range needed for the recursion.
                end = max(c+1, R)
                for s in range(end+4):
                    coefficient(k, R, c, s)
                    counts["Pfaff identities"] += 1
                small = R < c+1-2*k
                for r in range(11):
                    ans = ()
                    for j in range(min(r, end)+1):
                        v = mul(C(c+1-k, j), C(R-j+k, k))
                        ans = add(ans, mul(v, G(c, r-j)), (-1)**j)
                    assert clean(ans) == columns(k, R, c, r), (k, R, c, r)
                    counts["extended" if small else "short"] += 1
                    if k > c+1:
                        counts["split bundle"] += 1
        columns.cache_clear()
    for s, v in sorted(counts.items()):
        print(s, v)
    # The extended convention at k=1 really matters.
    assert columns(1, 0, 3, 2) == (1,)*7
    assert sum(G(3, 2)) == 10
    print("k=1 R=0 c=3 r=2, correct and prematurely cut dimensions", 7, 10)


if __name__ == "__main__":
    main()
