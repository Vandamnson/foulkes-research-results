"""Test the signed graph rule on ordered monomials, before averaging."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations
from math import prod
from random import Random

assert __debug__


def parity(seq):
    return (-1)**sum(x > y for i, x in enumerate(seq) for y in seq[i+1:])


def det(p, cols, rows, m):
    out = Counter()
    for perm in permutations(rows):
        idx = tuple(i*m+j for i, j in zip(cols, perm))
        s = parity(perm)
        for t, c in p.items():
            k = s*c*prod(t[i] for i in idx)
            if k:
                u = list(t)
                for i in idx:
                    u[i] -= 1
                out[tuple(u)] += k
    return {t: c for t, c in out.items() if c}


def transfer(p, rec, donor, m):
    out = Counter()
    for t, c in p.items():
        for j in range(m):
            k = c*t[donor*m+j]
            if k:
                u = list(t)
                u[donor*m+j] -= 1
                u[rec*m+j] += 1
                out[tuple(u)] += k
    return {t: c for t, c in out.items() if c}


def match(edges, r):
    if not edges:
        yield ()
        return
    ab = edges[-1]
    for z in match(edges[:-1], r):
        if r in ab:
            yield z+(r,)
        else:
            for x in ab:
                if x not in z:
                    yield z+(x,)


def run(m, graphs, choices, seed):
    rng = Random(seed)
    vertices = list(range(m+1))
    rows = tuple(range(m-1))
    tests = nonzero = count = 0
    for _ in range(choices):
        for r in vertices:
            old = [j for j in vertices if j != r]
            t = [0]*(m*(m+1))
            for c in old:
                for _ in range(m+1):
                    t[c*m+rng.randrange(m)] += 1
            base = {tuple(t): 1}
            p = base
            for j in old:
                p = transfer(p, r, j, m)

            @cache
            def rhs(v, J):
                out = base
                for j in old:
                    for _ in range(v[j]):
                        out = det(out, [x for x in old if x != j], rows, m)
                for j in J:
                    out = transfer(out, r, j, m)
                return out

            for g in graphs:
                lhs = p
                for e in g:
                    lhs = det(lhs, [x for x in vertices if x not in e], rows, m)
                total = Counter()
                for z in match(g, r):
                    v = [0]*(m+1)
                    sg = 1
                    for (x, y), j in zip(g, z):
                        left = y if j == x else x
                        v[left] += 1
                        actual = [j if i == r else i for i in vertices if i not in (x, y)]
                        assert sorted(actual) == [i for i in old if i != left]
                        sg *= parity(actual)
                    J = tuple(i for i in old if i not in z)
                    for t0, c in rhs(tuple(v), J).items():
                        total[t0] += sg*c
                    count += 1
                assert lhs == {k: v for k, v in total.items() if v}, (m, r, g)
                nonzero += bool(lhs)
                tests += 1
    assert nonzero and tests > nonzero
    print("a", m, "graph-input-receiver tests", tests, "nonzero", nonzero,
          "assignments", count)


if __name__ == "__main__":
    for a in (2, 3):
        edges = list(combinations(range(a+1), 2))
        G = [g for q in range(1, a+1) for g in combinations_with_replacement(edges, q)]
        run(a, G, 3, 1567+a)
    G = [((0, i), (0, j), (0, k)) for i, j, k in combinations(range(1, 5), 3)]
    G += [((0, 1), (0, 1), (0, 2), (1, 3)), ((1, 2), (1, 2), (3, 4), (3, 4))]
    run(4, G, 1, 123)
