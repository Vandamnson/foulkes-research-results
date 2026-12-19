"""Expand (11) and the marked and unmarked tests of (14)-(15) exactly."""
from itertools import combinations, permutations
from collections import Counter
from math import factorial, prod
from fractions import Fraction
from functools import cache
assert __debug__


@cache
def signs(n):
    return [(p, (-1)**sum(i > j for k, j in enumerate(p) for i in p[:k]))
            for p in permutations(range(n))]


def initial(d):
    # The complementary pairs from Ground.md with 2d sites. Every
    # determinant has one site from each pair. Keep squarefree terms only.
    pairs = [s for s in combinations(range(2*d), d) if 0 in s][:d]
    terms = {(0,)*(2*d): 1}
    for i in range(2*d):
        cols = [2*j+int(i not in s) for j, s in enumerate(pairs)]
        out = Counter()
        for p, sign in signs(d):
            for mon, v in terms.items():
                u = list(mon)
                if any(u[j] & (1 << c) for j, c in zip(cols, p)):
                    continue
                for j, c in zip(cols, p):
                    u[j] += 1 << c
                out[tuple(u)] += v*sign
        terms = out
    assert len(terms) == 1 and sum(terms.values())
    print(f"d={d} sites={2*d} squarefree coefficient {sum(terms.values())}")


def expand(det_factors, scale=1):
    # A, Y1, Y2 are rows 0,1,2. A monomial is the sorted tuple of its entries.
    poly = {(): scale}
    for rows, cols in det_factors:
        assert len(rows) == len(cols) == len(set(cols))
        terms = [(tuple(3*cols[j]+r for j, r in zip(perm, rows)), s)
                 for perm, s in signs(len(cols))]
        new = Counter()
        for a, c in poly.items():
            for b, s in terms:
                new[tuple(sorted(a+b))] += c*s
        poly = {a: c for a, c in new.items() if c}
    return poly


def pairing(target, test):
    return sum(c*test.get(m, 0)*prod(factorial(i) for i in Counter(m).values())
               for m, c in target.items())


def rank(rows):
    pivots = {}
    for row in rows:
        row = list(map(Fraction, row))
        for i, v in pivots.items():
            row = [a-row[i]*b for a, b in zip(row, v)]
        k = next((i for i, a in enumerate(row) if a), None)
        if k is not None:
            pivots[k] = [a/row[k] for a in row]
    return len(pivots)


def marked(t, tall):
    # q=1, all block sizes 2. X degrees 2^(t-1),3. A single two-row
    # minor, when requested, can use any pair of occupied sites.
    b = 2*t+2
    i, j = t-2, t-1
    pairs = list(combinations(range(t), 2)) if tall else [()]
    targets, tests, flags = [], [], []
    for swap in (False, True):
        for pair in pairs:
            counts = [2]*t
            counts[j-int(swap)] += 1
            small = list(pair)
            if swap:
                small = [i if k == j else j if k == i else k for k in small]
            y = [tuple(small)] if small else []
            for k in range(t):
                y.extend([(k,)]*(counts[k]-int(k in small)))
            # The D_0 factor of (A_r Y_s - A_s Y_r)^2 is -2 A_r A_s.
            a = [j if swap and k == i else k for k in range(b)]
            g = [((0,), (k,)) for k in a]
            g += [(tuple(range(1, len(f)+1)), f) for f in y]
            targets.append(expand(g, -2))
            flags.append(swap)
            start = [k for k in range(t) if k not in small and k not in (i,j)][:2]
            assert len(start) == 2
            for k in start:
                y.remove((k,))
            order = start+[i,j]+[k for k in range(b) if k not in start+[i,j]]
            block = {x: h//2 for h, x in enumerate(order)}
            need = lambda f: max(block[x] for x in f)
            pool = [x for x in a if x not in start]
            testspec = [((0,1), tuple(start))]*2
            for f in sorted(y, key=need, reverse=True):
                x = max(pool, key=block.get)
                assert block[x] > need(f)
                pool.remove(x)
                testspec.append((tuple(range(len(f)+1)), (x,)+f))
            testspec += [((0,), (x,)) for x in pool]
            tests.append(expand(testspec))
    table = [[pairing(a, p) for a in targets] for p in tests]
    gram = [[pairing(a, p) for a in targets] for p in targets]
    assert table == gram
    assert all(v == 0 for row, s in zip(table, flags) for v, z in zip(row, flags) if s != z)
    assert rank(table) == 2*(t-1 if tall else 1)
    print(f"q=1 b={b} t={t} Y rows={1+int(tall)} tests={len(table)} "
          f"rank={rank(table)} full Gram identity, both cross blocks zero")


if __name__ == "__main__":
    initial(2)
    initial(3)
    marked(4, False)
    marked(6, True)
