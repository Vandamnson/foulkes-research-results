"""Test the signed triple rule on ordered monomials, before averaging."""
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


def run(a, graphs, choices, seed):
    rng = Random(seed)
    vertices = list(range(a+1))
    rows = tuple(range(a-2))
    tests = nonzero = count = 0
    for _ in range(choices):
        for r in vertices:
            old = [j for j in vertices if j != r]
            t = [0]*(a*(a+1))
            for c in old:
                for _ in range(a+1):
                    t[c*a+rng.randrange(a)] += 1
            base = {tuple(t): 1}
            p = base
            for j in old:
                p = transfer(p, r, j, a)

            @cache
            def rhs(pairs, J):
                out = base
                for e in pairs:
                    out = det(out, [x for x in old if x not in e], rows, a)
                for j in J:
                    out = transfer(out, r, j, a)
                return out

            for g in graphs:
                lhs = p
                for e in g:
                    lhs = det(lhs, [x for x in vertices if x not in e], rows, a)
                total = Counter()
                for z in match(g, r):
                    pairs = []
                    sg = 1
                    for e, j in zip(g, z):
                        left = tuple(i for i in e if i != j)
                        pairs.append(left)
                        actual = [j if i == r else i for i in vertices if i not in e]
                        assert sorted(actual) == [i for i in old if i not in left]
                        sg *= parity(actual)
                        if r == 0 and r not in e:
                            # Cofactor sign times the block sign times Laplace sign.
                            tail = [i for i in old if i not in e]
                            assert parity(actual) == (parity(list(left)+sorted(actual))
                                                     *parity(list(e)+tail)*(-1)**e.index(j))
                    J = tuple(i for i in old if i not in z)
                    for t0, c in rhs(tuple(sorted(pairs)), J).items():
                        total[t0] += sg*c
                    count += 1
                assert lhs == {k: v for k, v in total.items() if v}, (a, r, g)
                nonzero += bool(lhs)
                tests += 1
    assert nonzero and tests > nonzero
    print("a", a, "triple-input-receiver tests", tests, "nonzero", nonzero,
          "assignments", count)


if __name__ == "__main__":
    for a in (3, 4):
        triples = list(combinations(range(a+1), 3))
        G = [g for q in range(1, a+1) for g in combinations_with_replacement(triples, q)]
        run(a, G, 2 if a == 3 else 1, 1567+a)
    G = [((1,2,3), (1,2,4), (1,3,4), (2,3,4)),
         ((0,1,2), (1,2,3), (1,2,3), (1,2,3), (1,2,3))]
    run(5, G, 1, 123)
