"""Directed edges, coefficients, and two-row polarization for Sections 4-5."""
from collections import Counter
from itertools import product, permutations, combinations
from math import factorial, prod, comb

assert __debug__


def build(w, H):
    n, D = len(w), sum(w)
    r = n//2
    M = max(H+2, 2*((D+2*r-1)//(2*r)))
    capacities = [(M-x)//2 for x in w]
    parts = (range(r), range(r,n))
    edges = []
    for k in (0,1):
        for i in parts[k]:
            for _ in range(w[i]//2):
                j = next(j for j in parts[1-k] if capacities[j])
                edges.append((i,j))
                capacities[j] -= 1
    deg = Counter(i for e in edges for i in e)
    assert max(2*x for x in deg.values()) <= M
    return edges


def expand(n, edges):
    out = Counter({(0,)*n:1})
    for i, j in edges:
        new = Counter()
        for old, count in out.items():
            for k, c in ((0,1), (1,-2), (2,1)):
                x = list(old)
                x[i] += k
                x[j] += 2-k
                new[tuple(x)] += c*count
        out = new
    return out


def coefficients():
    count = terms = 0
    for n in range(2,7):
        for halves in product(range(1,4), repeat=n):
            if sum(halves) > 7:
                continue
            w = tuple(2*x for x in halves)
            for H in sorted({max(w)-2, max(w)-1, max(w)+3}):
                if H < 1:
                    continue
                edges = build(w,H)
                P = expand(n,edges)
                assert P[w] > 0
                even = [v for e,v in P.items() if all(x%2 == 0 for x in e)]
                assert min(even) >= 0
                assert sum(P[s] for s in permutations(w)) > 0
                terms += len(even)
                count += 1
    print("directed constructions, even monomials", count, terms)


def polarization():
    tests = edges_checked = 0
    # Index 0 denotes a letter missing from the first site.
    for w in ((2,2), (2,4), (2,2,2), (2,2,2,2), (2,4,2)):
        n, D = len(w), sum(w)
        z = D//2
        edges = build(w, max(1,max(w)-2))
        directions = [tuple(int(k == i)-int(k == j) for k in range(n))
                      for i,j in edges for _ in range(2)]
        P = expand(n, edges)
        d0, ds = z-1, z+1
        # At the two maxima form every assignment of the edge list to the
        # two kinds of omissions, expanding its two products of linear forms.
        expansions = []
        for S in combinations(range(D),d0):
            T = [i for i in range(D) if i not in S]
            def linear(indices):
                poly = Counter({(0,)*n: 1})
                for idx in indices:
                    nxt = Counter()
                    for old, c in poly.items():
                        for k, b in enumerate(directions[idx]):
                            if b:
                                new = list(old)
                                new[k] += 1
                                nxt[tuple(new)] += c*b
                    poly = nxt
                return poly
            expansions.append((linear(S),linear(T)))
            edges_checked += 1
        # Independent finite-difference polarization of a common direction.
        sums = Counter()
        for mask in range(1 << D):
            v = tuple(sum(directions[i][k] for i in range(D) if mask >> i & 1)
                      for k in range(n))
            sums[v] += (-1)**(D-mask.bit_count())
        def weights(d,k):
            if k == 1:
                yield (d,)
                return
            for h in range(d+1):
                for tail in weights(d-h,k-1):
                    yield (h,)+tail
        for a,b in product(weights(d0,n), weights(ds,n)):
            ab = tuple(u+v for u,v in zip(a,b))
            left = sum(A[a]*B[b] for A,B in expansions)
            left *= prod(factorial(r) for r in a+b)
            middle = sum(c*prod(t**r for t,r in zip(v,ab)) for v,c in sums.items())
            right = P[ab]*prod(factorial(r) for r in ab)
            assert left == middle == right
            tests += 1
        assert len(expansions) == comb(D,d0)
    print("mixed-direction assignments, polarized coefficients",edges_checked,tests)


if __name__ == "__main__":
    coefficients()
    polarization()
