"""Independent finite tests of the centered upper bounds and the sum of ideals."""
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import comb

P = 1000003


def rank(columns):
    pivots = {}
    for col in columns:
        c = col.copy()
        while c:
            top = max(c)
            if top not in pivots:
                z = pow(c[top], -1, P)
                pivots[top] = {j: z*a % P for j, a in c.items()}
                break
            z = c[top]
            for j, a in pivots[top].items():
                val = (c.get(j, 0) - z*a) % P
                if val:
                    c[j] = val
                else:
                    c.pop(j, None)
    return len(pivots)


@cache
def expansion(factors):
    # Each variable is encoded by the index of its site and its letter.
    # A missing negative endpoint denotes an ordinary variable.
    if not factors:
        return {(): 1}
    x, y = factors[0]
    out = {}
    for mon, c in expansion(factors[1:]).items():
        for i, sgn in ((x, 1), (y, -1)):
            if i is None:
                continue
            target = tuple(sorted(mon + (i,)))
            out[target] = (out.get(target, 0) + sgn*c) % P
    return {m: c for m, c in out.items() if c}


def test(m, n, t):
    d = (m-1)*n
    dim = comb(t+d-1, t)
    columns = []
    for mon in combinations_with_replacement(range(d), t):
        terms = expansion(tuple((i, d+i%n) for i in mon))
        by_degree = {}
        for a, v in terms.items():
            wt = tuple(sum(x//n == j for x in a) for j in range(m))
            by_degree.setdefault(wt, {})[a] = v
        columns.append(by_degree)
    assert len(columns) == dim

    @cache
    def orders(S, order):
        if order > t:
            return []
        # In R use the coordinates y_i - y_last for i < last.
        pivot = S[-1]
        pairs = [(i*n+j, pivot*n+j if pivot < m-1 else None)
                 for i in S[:-1] for j in range(n)]
        out = []
        for v in combinations_with_replacement(pairs, order):
            for w in combinations_with_replacement(range(d), t-order):
                out.append(expansion(v + tuple((i, None) for i in w)))
        return out

    counts = partial = 0
    for beta in combinations_with_replacement(range(4), m):
        if sum(beta) < t:
            continue
        projected = rank({a: z for wt, part in col.items()
                          if all(x <= y for x, y in zip(wt, beta))
                          for a, z in part.items()} for col in columns)
        ideals = rank(v for s in range(2, m)
                      for S in combinations(range(m), s)
                      for v in orders(S, 1+sum(beta[i] for i in S)))
        assert projected + ideals == dim, (m, n, t, beta, projected, ideals)
        counts += 1
        partial += 0 < projected < dim
    print(m, n, t, dim, counts, partial, flush=True)
    expansion.cache_clear()


if __name__ == "__main__":
    assert __debug__
    print("prime", P)
    print("sites letters degree dimension tests partial-rank")
    for m, n in ((3, 2), (4, 1), (4, 2), (5, 1)):
        for t in range(1, 6):
            test(m, n, t)
