"""Joint kernel ranks in the partially transposed model vs mixed characters."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base/"cubic-projection"))
sys.path.insert(1, str(base/"two-deficits"))
from counts import multiplicity
from recovery import rank


def transpose(x):
    return tuple(sum(i > j for i in x) for j in range(max(x, default=0)))


def compute(n, M, a, b, core, k):
    wtY = transpose(a)
    wtZ = transpose(b)[:k]
    wtW = transpose(transpose(b)[k:])
    even = core+wtW
    odd = wtY+wtZ
    t, m = len(core), len(wtY)
    Y, Z = range(m), range(m, len(odd))
    W = range(t, len(even))
    assert n>=t+len(a)+len(b)
    assert sum(core)+sum(b)-sum(a)==n*M
    modes = []
    for i in range(m+1):
        for j in range(k+1):
            if M+i < j:
                continue
            for u in combinations(Y, i):
                for v in combinations(Z, j):
                    for f in combinations_with_replacement(range(len(even)), M+i-j):
                        modes.append((f, u+v))
    pos = {s: i for i, s in enumerate(modes)}
    parity = [(1+len(v))%2 for f, v in modes]
    weights = [tuple(f.count(i) for i in range(len(even)))+
               tuple(v.count(i) for i in range(len(odd))) for f, v in modes]

    def basis(rem, wt, start):
        if rem == 0:
            if not any(wt):
                yield ()
            return
        if max(wt[len(even):], default=0) > rem:
            return
        for i in range(start, len(modes)):
            rest = tuple(x-y for x, y in zip(wt, weights[i]))
            if min(rest) >= 0:
                for seq in basis(rem-1, rest, i+parity[i]):
                    yield (i,)+seq

    @lru_cache(None)
    def outputs(i):
        f, v = modes[i]
        out = []
        def add(key, even_out=None, odd_out=(), new_even=None, new_odd=None):
            g, w, c = list(f), list(v), 1
            if even_out is not None:
                if even_out not in g:
                    return
                c *= g.count(even_out)
                g.remove(even_out)
            for x in odd_out:
                if x not in w:
                    return
                c *= (-1)**w.index(x)
                w.remove(x)
            if new_even is not None:
                g.append(new_even)
            if new_odd is not None:
                if new_odd in w:
                    return
                c *= (-1)**sum(x < new_odd for x in w)
                w.append(new_odd)
            j = pos[tuple(sorted(g)), tuple(sorted(w))]
            out.append((key, j, c, parity[i]^parity[j]))
        for group in (range(t), W):
            for x in list(group)[1:]:
                add(("raiseE", x), x, (), x-1)
        for group in (Y, Z):
            for x in list(group)[1:]:
                add(("raiseO", x), None, (x,), None, x-1)
        for w in W:
            for z in Z:
                add(("DW", w, z), w, (), None, z)
            for x in range(t):
                add(("AW", w, x), w, (), x)
        for z in Z:
            for x in range(t):
                add(("AZ", z, x), None, (z,), x)
        for y in Y:
            for x in range(t):
                add(("B", y, x), x, (y,))
            for z in Z:
                add(("CZ", y, z), None, (y, z))
            for w in W:
                add(("CW", y, w), w, (y,))
        return out

    def column(seq):
        out = Counter()
        pref = 0
        for i, x in enumerate(seq):
            other = seq[:i]+seq[i+1:]
            for tag, val, c, op in outputs(x):
                if parity[val] and val in other:
                    continue
                crossings = sum(parity[y] for y in seq[:i] if y > val)
                crossings += sum(parity[y] for y in seq[i+1:] if y < val)
                out[tag, tuple(sorted(other+(val,)))] += c*(-1)**(op*pref+crossings*parity[val])
            pref += parity[x]
        return out

    vectors = list(basis(n, even+odd, 0))
    result = len(vectors)-rank(column(v) for v in vectors)
    standard = multiplicity(n, core+b, a, M)
    print("n", n, "alpha beta", a, b, "core", core, "k", k,
          "basis kernel mixed", len(vectors), result, standard)
    assert result == standard


if __name__ == "__main__":
    for a, b, core in [((1,), (2, 1), (5, 3)), ((2,), (2, 1), (5, 4)),
                       ((2, 1), (2,), (6, 5)), ((2,), (3, 1), (5, 3))]:
        for k in range(b[0]+1):
            compute(2+len(a)+len(b), 2, a, b, core, k)
