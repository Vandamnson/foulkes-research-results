"""Bracket expansions in one affine chart, and local extremal counts."""
from collections import Counter
from itertools import permutations, combinations, combinations_with_replacement


def poly(edges):
    # [ij] evaluated on (1,t_i),(1,t_j). Monomials are tuples of indices.
    r = {(): 1}
    for i, j in edges:
        s = Counter()
        for mon, c in r.items():
            s[tuple(sorted(mon+(j,)))] += c
            s[tuple(sorted(mon+(i,)))] -= c
        r = s
    return {m: n for m, n in r.items() if n}


def combine(terms):
    p = Counter()
    for factor, edges in terms:
        for m, n in poly(edges).items():
            p[m] += factor*n
    return {m: n for m, n in p.items() if n}


def paths(c, x, y, d):
    p = [(c, x), (x, y), (y, d)]
    q = [(c, y), (y, x), (x, d)]
    diag = [(c, d), (x, y), (x, y)]
    assert not combine([(1, p), (1, q), (1, diag)])
    alt = [[(c, x), (x, y), (y, d)], [(d, x), (x, y), (y, c)]]
    assert not combine([(1, p), (-1, q)]+[(-1, t) for t in alt])
    return p, diag, alt


def sign(p):
    return (-1)**sum(i > j for i, j in combinations(p, 2))


def verify():
    p, a, b = paths(1, 2, 3, 4)
    q, c, d = paths(5, 6, 7, 8)
    # Evaluate the polarized determinant for the two alternating pieces.
    # Splitting v=c+d in the two copies of [v,t] gives two orders.
    terms = [(2, a+c)] + [(-2, x+c) for x in b] + [(-2, a+x) for x in d]
    for perm in permutations(range(3)):
        for v in permutations([1, 4]):
            for w in permutations([5, 8]):
                edges = []
                for i, j in enumerate(perm):
                    for r in range(2):
                        edges.append(((v[r], 2, 3)[i], (w[r], 6, 7)[j]))
                assert any(edges.count((i, j)) == 2
                           for i in [2, 3] for j in [6, 7])
                terms.append((sign(perm), edges))
    assert combine(terms) == {m: 8*n for m, n in poly(p+q).items()}
    print("two paths, signed summands", len(terms), "monomials", len(poly(p+q)))


def graphs():
    tested = cases = odd = 0
    for n in range(2, 7):
        for k in range(1, 8):
            for g in combinations_with_replacement(list(combinations(range(n), 2)), k):
                deg = Counter(x for edge in g for x in edge)
                if len(deg) != n:
                    continue
                tested += 1
                h = sum(d >= 2 for d in deg.values())
                score = 2*h-k
                if any(2 not in (deg[a], deg[b]) for a, b in g):
                    continue
                m = sum(deg[a] == deg[b] == 2 for a, b in g)
                assert score == 2*sum(d >= 3 for d in deg.values())+m
                if m:
                    cases += 1
                t = sum(d == 2 for d in deg.values())
                assert 2*t == k+m
                assert 2*(t-m) == sum(d for d in deg.values() if d != 2)
                assert 2*(t-m) == k-m
                odd += k % 2
    assert odd and cases
    print("graphs", tested, "with m>0 after deletion test", cases, "odd after test", odd)


if __name__ == "__main__":
    verify()
    graphs()
