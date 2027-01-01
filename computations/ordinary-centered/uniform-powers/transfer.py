"""Exact scalar-free transfer on Schur modules at every anchor.

Column order in the elimination tests inclusion of the joint kernel in
F_E before any orthogonal section is taken. Use t-power padding to d.
"""
from functools import cache
from itertools import combinations_with_replacement
from math import lcm, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"growing-row-sum"))
from growing_restriction import multiminors, supported, residual, insert, plus

assert __debug__


def check(N, nu, cutoff):
    n = N - 1
    E = N - nu[0]
    d = sum(nu)//n
    assert 0 <= d <= 2 and len(nu) <= n
    assert not cutoff or len(nu) + cutoff + 1 <= E
    coords = [{i: 1} for i in range(n)] + [{i: -1 for i in range(n)}]
    # Index n represents w. N e_j - w represents a scaled raw old label.
    old = [{**{k: N*t for k, t in e.items()}, n: -1} for e in coords]
    A = supported(nu, old + [{n: 1}], E)
    B = supported(nu, coords, cutoff)
    samples = list(combinations_with_replacement(range(n), d))

    @cache
    def terms(mon, i, sample):
        # Use n(e_j + (x-1) A_i e_j) to separate beta and
        # w -> y + z e_i for the divided transfer.
        r = sum(j == n for row, j in mon)
        h = max(0, r-d)
        t = max(1, len(sample))
        # Scale every factor by n and restore ordinary powers of the
        # derivation. The remaining common scale is n**sum(nu).
        out = {(0, 0, ()): n**r * factorial(h) * t**max(0, d-r)}
        for row, j in mon:
            L = {}
            if j == n:
                for k in sample:
                    plus(L, {(0, 0, k): 1})
                for k, a in coords[i].items():
                    plus(L, {(0, 1, k): a})
            else:
                L[0, 0, j] = n
                alpha = n if j == i else -1
                for k, a in coords[i].items():
                    plus(L, {(0, 0, k): -alpha*a, (1, 0, k): alpha*a})
            accum = {}
            for (beta, z, m), a in out.items():
                for (u, v, k), b in L.items():
                    if beta+u <= d and z+v <= h:
                        p = (beta+u, z+v, tuple(sorted(m+((row, k),))))
                        accum[p] = accum.get(p, 0) + a*b
            out = {p: a for p, a in accum.items() if a}
        return {(beta, m): a for (beta, z, m), a in out.items() if z == h}

    matrix = {}
    basis = list(multiminors(nu, [{i: 1} for i in range(N)]))
    for f in basis:
        block = {}
        for i in range(N):
            for sample in samples:
                g = {}
                for mon, c in f.items():
                    plus(g, terms(mon, i, sample), c)
                for j in range(d+1):
                    poly = {m: a for (b, m), a in g.items() if j == b}
                    for m, a in residual(B, poly).items():
                        block[0, i, sample, j, m] = a
        for m, a in residual(A, f).items():
            block[1, m] = a
        scale = lcm(*(a.denominator for a in block.values()))
        insert(matrix, {m: int(a*scale) for m, a in block.items()})
    # Every pivot should occur among the output columns.
    assert all(mark[0] == 0 for mark in matrix)
    print(N, nu, d, cutoff, len(basis), len(A), len(B), len(matrix),
          len(basis)-len(matrix), flush=True)
    terms.cache_clear()


if __name__ == "__main__":
    print("N nu d cutoff dimension F_E F_cutoff output-rank kernel")
    for N, nu, cutoff in [
        (4, (2,), 0), (4, (2, 1), 0), (4, (3, 1), 0),
        (4, (2, 2), 0), (4, (2, 1, 1), 0), (4, (3, 2), 0),
        (4, (3, 2, 1), 0), (5, (3, 1), 0), (5, (3, 1, 1), 0),
        (6, (3,), 1), (7, (4,), 1),
    ]:
        check(N, nu, cutoff)
