"""Check generation on ordered binary slots and the Kostant length test."""
from itertools import product, combinations, combinations_with_replacement
from collections import Counter
from math import prod
from transfer import insert


def ordered(degrees):
    s = len(degrees)
    choices = [list(combinations(range(s), j)) for j in range(s+1)]
    basis = {}
    for alpha in product(*(range(d) for d in degrees)):
        for sets in choices:
            col = {tuple(a+(i in S) for i, a in enumerate(alpha)): 1 for S in sets}
            insert(basis, col)
    return len(basis), prod(d+1 for d in degrees)


def shuffles():
    count = 0
    for m in range(1, 41):
        for l in range(1, m+1):
            nu = [2]*l+[1]*(m-l)
            for r, t in combinations_with_replacement(range(m+1), 2):
                if not t:
                    continue
                gamma = {}
                for i, part in enumerate(nu, 1):
                    shift = (i <= r)+(i <= t)
                    gamma[i+2-shift] = part-shift
                # A partial list of parts must extend to a partition.
                L = list(gamma.values())
                if min(L) < 0 or L != sorted(L, reverse=True):
                    continue
                height = max((i for i in gamma if gamma[i]), default=0)
                assert height+r+t >= m+l
                count += 1
    return count


def main():
    count = 0
    for s in range(3, 5):
        for c in range(s, s+2):
            for e in combinations_with_replacement(range(3), s):
                if c == s and min(e) == 2:
                    continue
                r, dim = ordered([c+1-i for i in e])
                assert r == dim
                count += 1
    r, dim = ordered([2, 2, 2])
    assert r < dim
    print("full ordered ranks", count)
    print("all uses equal two, before averaging", r, "of", dim)
    print("admissible positive shuffles checked", shuffles())


if __name__ == "__main__":
    main()
