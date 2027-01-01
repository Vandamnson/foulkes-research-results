"""Test the two-factor restriction on multilinear inputs.

The theorem is independent of these computations. No packages required.
"""
from random import Random
from itertools import combinations


def uniform_partition(s, b):
    if not s:
        yield ()
        return
    for rest in combinations(s[1:], b - 1):
        row = (s[0],) + rest
        left = tuple(i for i in s if i not in row)
        for q in uniform_partition(left, b):
            yield (row,) + q


def matching_columns(a, b):
    for blocks in uniform_partition(tuple(range(a*b)), b):
        which = [None] * (a*b)
        for j, t in enumerate(blocks):
            for k in t:
                which[k] = j
        yield tuple(which)


def is_transversal(test, column, a):
    return all(len({column[i] for i in block}) == a for block in test)


def restriction(a, b):
    # In these cases b-a+2 leaves at most one letter at each site.
    assert 2 <= a <= 3 and a <= b
    N = a*b
    cols = list(matching_columns(a, b))
    n = len(cols)
    tests = list(uniform_partition(tuple(range(N)), a))
    Random(5*a+b).shuffle(tests)
    # For a=3 the remaining three singletons are forced. Each last
    # transversal in 'tests' is equivalent to those three singletons.
    p = 1009
    pivots = {}
    for count, t in enumerate(tests, 1):
        read = t if a == 2 else t[:-1]
        row = [int(is_transversal(read, c, a)) for c in cols]
        assert all(bool(v) == is_transversal(t, c, a) for v,c in zip(row, cols))
        for j in range(n):
            if not row[j]:
                continue
            if j not in pivots:
                inv = pow(row[j], -1, p)
                pivots[j] = [(i,row[i]*inv % p) for i in range(j,n) if row[i]]
                break
            k = row[j]
            for i,x in pivots[j]:
                row[i] = (row[i] - k*x) % p
        if len(pivots) == n:
            break
    print((a,b), "all input partitions", n, "tests used", count,
          "rank mod", p, len(pivots))
    assert len(pivots) == n


if __name__ == "__main__":
    for pair in ((2,2),(2,3),(2,4),(2,5),(2,6),(3,3)):
        restriction(*pair)
