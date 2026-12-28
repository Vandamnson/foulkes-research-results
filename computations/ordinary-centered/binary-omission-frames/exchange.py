"""Boundary tests for the degree reduction in the coefficient proof."""
from itertools import product, combinations_with_replacement
from collections import Counter

assert __debug__


def bad_stars(m):
    # Retained degree m or m-1 at 0, all other degrees positive.
    # Enumerate up to relabeling. In the second case let the unique
    # off-star edge use 1 and 2.
    for d in (m-1, m):
        if d == m:
            yield [(0,i) for i in range(1,m)]+[(0,1)]
        if d == m-1:
            for x,y in combinations_with_replacement(range(1,5),2):
                yield [(1,2)]+[(0,i) for i in range(3,m)]+[(0,x),(0,y)]


def check():
    tests = Counter()
    for m in (10,12,14,16):
        for edges in bad_stars(m):
            deg = Counter(v for e in edges for v in e)
            assert len(edges) == len(deg) == m
            d = deg[0]
            r = d-m+2
            leaves = {v for y,v in edges if y == 0 and deg[v] == 1}
            # Separated edge profiles record incidence with y and with L.
            for profile in product(((0,0),(0,1),(1,0),(1,1)), repeat=4):
                if not sum(t for _,t in profile):
                    continue
                if d+sum(s for s,_ in profile) > m+2:
                    continue
                assert sum(1-s for s,_ in profile) >= r
                if profile.count((0,0)) >= r:
                    tests["direct"] += 1
                else:
                    touched = sum(2-t-s for s,t in profile)
                    assert touched <= r+3
                    assert len(leaves)-touched >= r
                    tests["leaf"] += 1
                assert max(deg[i] for i in range(1,m))+r <= m-2
    print("star exchanges", dict(sorted(tests.items())))


if __name__ == "__main__":
    check()
