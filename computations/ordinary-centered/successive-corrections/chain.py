"""Check the sign model via successive commutator quotients over Q."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "square-correction"))
from eliminate import null


def add(row, vector, scale):
    for key, v in vector.items():
        row[key] = row.get(key, 0)+scale*v
        if not row[key]:
            del row[key]


class Quotient:
    def __init__(self):
        self.relations = {}

    def reduce(self, row):
        ans = {}
        while row:
            i = max(row)
            x = row[i]
            if i in self.relations:
                add(row, self.relations[i], -x)
            else:
                ans[i] = row.pop(i)
        return ans

    def impose(self, row):
        v = self.reduce(row)
        if v:
            i = max(v)
            self.relations[i] = {j: Q(x, v[i]) for j, x in v.items()}


def step(w, before, now, maps):
    # Quotient W tensor D_n by all w v f - v w f from D_(n-1).
    # Old relations are imposed on the last letters. Commuting the first
    # two makes all letters symmetric because the last letters already are.
    q = Quotient()
    for e in range(before):
        for i, j in combinations(range(w), 2):
            u = maps.get((i, e))
            v = maps.get((j, e))
            if not (u or v):
                continue
            row = {i*now+t: c for t, c in (v or {}).items()}
            row.update({j*now+t: -c for t, c in (u or {}).items()})
            q.impose(row)
    free = [i for i in range(w*now) if i not in q.relations]
    numbers = {v: i for i, v in enumerate(free)}
    nxt = {}
    for i in range(w*now):
        r = q.reduce({i: 1})
        if r:
            nxt[divmod(i, now)] = {numbers[v]: c for v, c in r.items()}
    return len(free), nxt


def run(s, r):
    n = 2*s-1
    x = list(product(range(r), range(n)))
    g = list(product(range(r), combinations(range(n), s)))
    t = list(product(range(r), combinations(range(n), s+1)))
    xi = {v: k for k, v in enumerate(x)}
    gi = {v: k for k, v in enumerate(g)}
    special = tuple(range(s+1))
    # Equal sign characters have the same representative modulo the checks.
    parity = [sum(1 << xi[j, i] for i in special) for j in range(r)]
    def char(bits):
        for j in reversed(range(1, r)):
            if bits & (1 << xi[j, 0]):
                bits ^= parity[j] ^ parity[0]
        return bits
    assert len({char(sum(1 << xi[j, i] for i in S)) for j, S in g}) == len(g)
    # These computations build both rows of the dual and columns of products.
    maps = {}
    for b, (j, T) in enumerate(t):
        row = [(j, i) for i in T]
        if j+1 < r and T == special:
            row.append((j+1, 0))
        weight = char(sum(1 << xi[j, i] for i in T))
        for k, i in row:
            S = tuple(y for y in T if y != i)
            assert char((1 << xi[k, i])+sum(1 << xi[k, y] for y in S)) == weight
            maps.setdefault((xi[k, i], gi[k, S]), {})[b] = 1
    assert all({j: 1} == maps[(xi[k, T[-1]], gi[k, T[:-1]])]
               for j, (k, T) in enumerate(t))

    # Compute the quotient by the products of earlier groups, then solve
    # all equalities for a diagonal map of generators. Only products on
    # squarefree sets in a single group can have any nonzero value.
    rounds = []
    for first in range(r):
        q = Quotient()
        for (i, e), v in maps.items():
            if g[e][0] < first:
                q.impose(v.copy())
        assert len(q.relations) == first*comb(n, s+1)
        eqs = []
        for k, S in g:
            if k < first:
                row = [0]*len(g)
                row[gi[k, S]] = 1
                eqs.append(row)
        for k, T in t:
            terms = []
            for i in T:
                col = gi[k, tuple(y for y in T if y != i)]
                terms.append((col, q.reduce(maps[xi[k, i], col].copy())))
            a, u = terms[0]
            for b, v in terms[1:]:
                for slot in u.keys() | v.keys():
                    row = [0]*len(g)
                    row[a] = u.get(slot, 0)
                    row[b] = -v.get(slot, 0)
                    eqs.append(row)
        solutions = null(eqs, len(g))
        assert solutions == [[int(k == first) for k, S in g]]
        rounds.append(sum(bool(c) for c in solutions[0]))
    dims = [len(g), len(t)]
    for d in range(2, s+1):
        size, maps = step(len(x), dims[-2], dims[-1], maps)
        expected = r*comb(n, s+d)-(r-1)*comb(n-s-1, d-1)
        assert size == expected
        dims.append(size)
    assert dims[-2:] == [1, 0]
    print("s", s, "groups", r, "dimensions", dims, "reached at each round", rounds)


if __name__ == "__main__":
    for pair in ((4, 2), (4, 4), (5, 3)):
        run(*pair)
