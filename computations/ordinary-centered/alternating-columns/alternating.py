"""Test alternating multiplicities with symmetric-group characters and row splits."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, permutations
from math import factorial, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import partitions, interlace
assert __debug__


@cache
def dim(sh):
    # Branching in the Young lattice.
    return sum(dim(t) for t in interlace(sh) if sum(t)+1 == sum(sh)) if sh else 1


@cache
def weight(pi, w):
    # Assign cycles to letters of a monomial of weight w.
    if min(w, default=0) < 0:
        return 0
    if not pi:
        return int(not any(w))
    return sum(weight(pi[1:], tuple(sorted(w[:i]+(v-pi[0],)+w[i+1:], reverse=True)))
               for i, v in enumerate(w) if v >= pi[0])


def char(sh, pi):
    # Weyl extraction from p_pi.
    out = 0
    for p in permutations(range(len(sh))):
        w = tuple(sorted((v-i+j for i, (v, j) in enumerate(zip(sh, p))), reverse=True))
        inv = sum(t > v for i, v in enumerate(p) for t in p[:i])
        out += (-1)**inv*weight(pi, w)
    return out


@cache
def split(sh, J):
    rows = tuple(t for t in sh if t >= J)
    rest = sh[len(rows):]
    s = sum(rest)
    size = (factorial(sum(sh))//(prod(map(factorial, rows))*factorial(s)))*dim(rest)
    assert dim(sh) <= size <= 4**sum(rows)*dim(sh)
    return size, s, dim(rest), len(rows)


def test(v, H, r):
    cycles = list(partitions(v, v))
    shapes = list(partitions(v, H))
    irreps = {sh: [char(sh, pi) for pi in cycles] for sh in shapes}
    order = factorial(v)
    signed = []
    for pi in cycles:
        z = prod(k**t*factorial(t) for k, t in Counter(pi).items())
        signed.append((-1)**(v-len(pi))*(order//z))
    for sh, row in irreps.items():
        assert row[-1] == dim(sh)
        assert sum(abs(n)*x*x for n, x in zip(signed, row)) == order
    count = nonzero = proper = forced = 0
    for group in combinations_with_replacement(shapes, r):
        c, rem = divmod(sum(n*prod(a) for n, *a in zip(signed, *(irreps[t] for t in group))), order)
        assert rem == 0 and c >= 0
        count += 1
        nonzero += c > 0
        full = prod(dim(sh) for sh in group)
        assert c*max(dim(sh) for sh in group)**2 <= full
        upper = full
        for J in range(H, v+2):
            sizes, residuals, dims, rows = zip(*(split(sh, J) for sh in group))
            m = max(0, v-sum(residuals))
            # At least m letters are in labeled rows in every factor.
            # Project on these and on one entire disjoint residual set.
            bound = prod(sizes)//(factorial(m)*max(dims)**2)
            if m > prod(rows):
                bound = 0
            upper = min(upper, bound)
        assert c <= upper, (group, c, upper)
        proper += upper < full
        forced += upper == 0
    print("v H r", v, H, r, "tuples", count, "nonzero", nonzero,
          "row split strictly below dimension", proper, "forced zero", forced)


if __name__ == "__main__":
    for v in range(3, 11):
        test(v, 3, 3)
    test(10, 2, 4)
    test(11, 3, 2)
    test(12, 3, 3)
