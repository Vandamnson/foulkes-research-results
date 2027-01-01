"""Direct small two-letter transfer matrices on equal-degree invariants."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb
from middle_check import rank


def equal_swaps(profile):
    return [(i, j) for i, j in combinations(range(len(profile)), 2)
            if profile[i] == profile[j]]


def normalize(monomial, profile):
    out = list(monomial)
    for d in set(profile):
        ix = [i for i, w in enumerate(profile) if w == d]
        for i, u in zip(ix, sorted(monomial[t] for t in ix)):
            out[i] = u
    return tuple(out)


def transfer(col, degrees, i, j, v):
    assert degrees[i]-degrees[j] >= v
    deg = list(degrees)
    deg[i] -= v
    deg[j] += v
    result = Counter()
    for m, c in col.items():
        for x in range(max(v-degrees[i]+m[i], 0), min(v, m[i])+1):
            n = list(m)
            n[i] -= x
            n[j] += x
            assert all(0 <= s <= d for s, d in zip(n, deg))
            result[tuple(n)] += c*comb(m[i], x)*comb(degrees[i]-m[i], v-x)
    return result, deg


def check(start, moves, require_symmetry=True):
    symmetric = True
    classes = defaultdict(Counter)
    for m in product(*(range(v+1) for v in start)):
        classes[normalize(m, start)][m] += 1
    target = []
    for col in classes.values():
        degrees = list(start)
        for i, j, v in moves:
            col, degrees = transfer(col, degrees, i, j, v)
        for i, j in equal_swaps(degrees):
            for m, c in col.items():
                n = list(m)
                n[i], n[j] = n[j], n[i]
                if col[tuple(n)] != c:
                    symmetric = False
        target.append(col)
    assert symmetric == require_symmetry
    assert rank(target) == len(classes)
    return tuple(degrees), len(classes)


def main():
    # Distinguish one of three equal donors. The other two have
    # the same outgoing moves, and the receivers become distinct.
    tests = [
        ((7, 7, 7, 0, 0), [(0, 3, 2), (1, 4, 1), (2, 4, 1), (0, 3, 1)]),
        ((8, 8, 8, 1, 0, 0), [(0, 4, 1), (1, 4, 1), (2, 5, 1), (2, 5, 2)]),
        ((11, 8, 8, 0, 0), [(1, 3, 1), (2, 3, 1), (0, 4, 3), (0, 3, 2)]),
        ((6, 6, 0), [(0, 2, 1), (1, 2, 1)]),
        ((6, 6, 6, 0), [(0, 3, 2)]),
    ]
    for start, moves in tests:
        end, r = check(start, moves)
        print(start, "to", end, "full input rank", r)
    # A collision of the marked degree with a receiver is forbidden.
    bad, _ = check((9, 8, 8, 0, 0), tests[2][1], require_symmetry=False)
    print("negative control at", bad, "fails the output symmetry test")


if __name__ == "__main__":
    main()
