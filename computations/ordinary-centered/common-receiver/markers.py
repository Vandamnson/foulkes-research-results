"""Receiver exclusions, label counts, signs and transfer ranges."""
from itertools import combinations, permutations, product
from math import comb


def sign(p):
    return (-1)**sum(i > j for i, j in combinations(p, 2))


def laplace():
    tested = 0
    for n in range(5, 10):
        for r in range(n):
            for tri in permutations(range(n), 3):
                tail = tuple(j for j in range(n) if j not in tri)
                orient = sign(tri+tail)
                choices = (tri.index(r),) if r in tri else range(3)
                for j in choices:
                    m, x, y = tri[j:]+tri[:j]
                    if r == m:
                        cofactor = sign((x, y)+tail)
                    else:
                        cof_order = tuple(m if i == r else i for i in tail)
                        cofactor = sign((x, y)+cof_order)
                    # Signs are taken on old slots with r removed.
                    assert orient*cofactor == (-1)**(r+int(r not in tri))
                    tested += 1
    print("ordered triple and choice signs", tested)


def arms(types, next_label=0):
    groups = []
    for d in types:
        count = 5 if d == 2 else 18
        main = list(range(next_label, next_label+count))
        extra = list(range(next_label+count, next_label+count+d-1))
        groups.append((main, extra))
        next_label += count+d-1
    return groups


def test():
    counts = {}
    for types in product([2, 3], repeat=3):
        r = types.count(3)
        groups = arms(types)
        k = sum(comb(d+2, 3) for d in types)
        s = sum(len(g) for g, _ in groups)
        free = sum(len(extra) for _, extra in groups)
        h = sum(3 if d == 2 else 11 for d in types)
        assert (k, s, free, h) == (12+6*r, 15+13*r, 3+r, 9+8*r)
        start = s+2*h
        assert start == 33+29*r
        matching = h+sum(1 if d == 2 else 6 for d in types)
        assert matching == 12+13*r
        assert start-(3*(3-r)+4*r+2*matching) == 2*r
        # A different receiver leaves two groups with no hit. On any
        # such group the all-X row can only use its last column.
        for other in range(start):
            forced = 0
            for d, (g, tail) in zip(types, groups):
                if other in g+tail:
                    continue
                top = [(i, i) for i in g] if d == 2 else [
                    (i, i, j) for i, j in zip(g[:9], g[9:])]
                top.append((-1, *tail))
                squarefree = [t for t in top if len(set(t)) == d]
                assert squarefree == [(-1, *tail)]
                forced += 1
            assert forced >= 2
        for a in range(start, start+100):
            D = a+1-k
            n = a-s
            count = n-free
            assert D >= h and count == D+2-h
            assert all(D > initial for initial in range(h, D))
            assert n >= (D-h)+5
            assert n-(D+1-h) >= 4
        counts[r] = start, k, s, h, matching
    print("cubics, minimum a, order, support, internal donors, matching")
    for r in sorted(counts):
        print(r, *counts[r])


if __name__ == "__main__":
    laplace()
    test()
