"""Traces on bidegree pieces of Schur functors, including exchanges and leakage."""
from fractions import Fraction as Q
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"full-rows"))
from casimir import basis, casimir, character, move


def run(d, p, threshold, k, n):
    A = list(basis(d, p, threshold))
    inside = set(A)
    block = {w: int(bool(sum(w[-k:]))) for w in A}
    sizes = [sum(v == b for v in block.values()) for b in range(2)]
    assert min(sizes) >= 1
    means = [[Q(sum(w[i] for w in A if block[w] == b), sizes[b]) for i in range(d)]
             for b in range(2)]
    shapes = {2: [(2,), (1, 1)], 3: [(3,), (2, 1), (1, 1, 1)]}[n]
    pis = [(pi, [character(sh, pi) for sh in shapes]) for pi in permutations(range(n))]
    rank, trace, wt, swaps, leaks = (Counter() for _ in range(5))
    for w in product(A, repeat=n):
        n1 = sum(block[h] for h in w)
        C = casimir(w, d, p)
        # Compute the two cross-block parts of sum E_ji E_ij separately.
        off = Counter()
        leak = 0
        for s in range(n):
            for i, j in product(range(d), repeat=2):
                if not w[s][j]:
                    continue
                y, x = move(w, s, i, j)
                if y[s] not in inside:
                    leak += x*y[s][i]
                elif block[y[s]] != block[w[s]]:
                    for t in range(n):
                        z, a = move(y, t, j, i)
                        if a and z[t] in inside and block[z[t]] != block[y[t]]:
                            off[z] += x*a
        for pi, chars in pis:
            v = tuple(w[j] for j in pi)
            for sh, h in zip(shapes, chars):
                key = sh, n1
                trace[key] += h*C.get(v, 0)
                swaps[key] += h*off[v]
                if v == w:
                    rank[key] += h
                    leaks[key] += h*leak
                    for i in range(d):
                        wt[key, i] += h*sum(t[i] for t in w)
    total = coupled = leaking = 0
    for (sh, n1), r in rank.items():
        if not r:
            continue
        total += 1
        key = sh, n1
        mean = [(n-n1)*x+n1*y for x, y in zip(*means)]
        assert all(wt[key, i] == r*mean[i] for i in range(d))
        var = trace[key]/r-sum((x-Q(n*p, d))**2 for x in mean)
        assert 0 <= swaps[key]+leaks[key] <= var*r
        assert var <= 6*p*(p+d)*n*(1+Q(n, min(sizes)))
        coupled += int(swaps[key] > 0)
        leaking += int(leaks[key] > 0)
        # The central symmetrizer is unnormalized, its scalar cancels.
        l = min(sizes)
        dim = {(2,): l*(l+1)//2, (1,1): l*(l-1)//2,
               (3,): l*(l+1)*(l+2)//6, (2,1): (l**3-l)//3,
               (1,1,1): l*(l-1)*(l-2)//6}[sh]
        assert r >= (2 if n == 2 else 6)*dim
    assert coupled > 0
    print("d p k n", d, p, k, n, "sizes", *sizes, "pieces exchanges leakage", total, coupled, leaking)


if __name__ == "__main__":
    for test in [(3, 3, 2, 1, 3), (4, 3, 2, 2, 3), (5, 3, 2, 1, 2),
                 (5, 5, 2, 2, 2), (6, 3, 2, 2, 2)]:
        run(*test)
