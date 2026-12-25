"""Build the joint kernel in the transposed superalgebra and compare with Newton counts."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cubic-projection"))
from counts import multiplicity, exterior, reductions
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "two-deficits"))
from recovery import rank as rational_rank


def check(n, t, core, alpha):
    tau = tuple(sum(x >= i for x in alpha) for i in range(1, alpha[0]+1))
    r, y = len(core), len(tau)
    assert sum(core)-sum(tau) == (t-1)*n
    modes = [(z, I) for i in range(y+1) for I in combinations(range(y), i)
             for z in combinations_with_replacement(range(r), t-1+i)]
    index = {a: i for i, a in enumerate(modes)}
    odd = [int(len(I) % 2 == 0) for z, I in modes]
    weights = [tuple(z.count(i) for i in range(r))+tuple(int(i in I) for i in range(y))
               for z, I in modes]

    def basis(a, w, start):
        if not a:
            if not any(w):
                yield ()
            return
        if sum(w[r:]) > a*y:
            return
        for j in range(start, len(modes)):
            x = tuple(u-v for u, v in zip(w, weights[j]))
            if min(x) >= 0:
                for tail in basis(a-1, x, j+odd[j]):
                    yield (j,)+tail

    @lru_cache(None)
    def outputs(j):
        z, I = modes[j]
        out = []
        for a in range(1, r):
            if a in z:
                b = list(z)
                b[b.index(a)] -= 1
                out.append((("raise", a), index[tuple(b), I], z.count(a), False))
        for a in range(1, y):
            if a in I and a-1 not in I:
                b = tuple(x-int(x == a) for x in I)
                out.append((("row", a), index[z, b], 1, False))
        for a in sorted(set(z)):
            v = z.index(a)
            for b, l in enumerate(I):
                key = z[:v]+z[v+1:], I[:b]+I[b+1:]
                out.append((("contract", a, l), index[key], (-1)**b*z.count(a), True))
        return out

    def column(U):
        out = Counter()
        prefix = 0
        for pos, j in enumerate(U):
            other = U[:pos]+U[pos+1:]
            for tag, z, c, deriv in outputs(j):
                if odd[z] and z in other:
                    continue
                sign = prefix*deriv
                if odd[z]:
                    sign += sum(odd[i] for i in U[:pos] if i > z)
                    sign += sum(odd[i] for i in U[pos+1:] if i < z)
                out[tag, tuple(sorted(other+(z,)))] += (-1)**sign*c
            prefix += odd[j]
        return {k: c for k, c in out.items() if c}

    words = list(basis(n, core+tau, 0))
    direct = multiplicity(n, core, alpha, t-1)
    val = len(words)-rational_rank(column(U) for U in words)
    print("n t", n, t, "positive", core, "tau", tau, "basis", len(words),
          "rational kernel", val, "mixed", direct)
    assert val == direct
    exterior.cache_clear()
    reductions.cache_clear()


if __name__ == "__main__":
    for alpha, E, u, v in [((2,), 1, 5, 3), ((2, 1), 1, 4, 3), ((2, 2), 1, 4, 2),
                           ((2, 2), 2, 5, 2), ((3, 1), 1, 4, 2), ((3, 1), 3, 4, 4),
                           ((3, 2), 1, 5, 0), ((3, 3), 1, 4, 0)]:
        check(5, 2, (7-v, 7-u, E), alpha)
    check(6, 3, (7, 4, 2, 1), (2,))
    check(6, 3, (7, 6, 1, 1), (2, 1))
