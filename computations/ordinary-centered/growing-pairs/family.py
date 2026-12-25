"""Test the exact-source family by untruncated exterior characters and Weyl extraction."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from math import comb, log


def member(m, g):
    a, d = 3*m+4, g+2
    b = a+g
    lam = (b+3,)*(2*m+2)+(b,)*m+(d-1,)*2
    assert b%2 == 0 and sum(lam) == a*b and len(lam) == a
    assert lam == tuple(sorted(lam, reverse=True))
    assert sum(max(b+1-i, 0) for i in lam[:-2]) == m
    mu = tuple(b+3-x for x in lam[::-1] if x < b+3)
    assert mu == (a+2, a+2)+(3,)*m and sum(mu) == 3*a
    return a, b, mu


def direct(m):
    a, b, mu = member(m, 2-m%2)
    k = len(mu)
    alph = [tuple(w.count(i) for i in range(k))
            for w in combinations_with_replacement(range(k), 3)]
    # Direct exterior power in dimension m+2. Every subset is counted once.
    char = Counter(tuple(map(sum, zip(*x))) for x in combinations(alph, a))
    assert sum(char.values()) == comb(comb(k+2, 3), a)
    value = sum((-1)**sum(i > j for l, i in enumerate(pi) for j in pi[l+1:])*
                char[tuple(w-i+pi[i] for i, w in enumerate(mu))]
                for pi in permutations(range(k)))
    assert value == 1
    print("m", m, "a", a, "even b", b, "weights", len(char),
          "subsets", sum(char.values()), "source", value)


if __name__ == "__main__":
    for m in (1, 2):
        direct(m)
    for m in range(1, 1001):
        a = 3*m+4
        g = int(log(a))
        g += (a+g)%2
        member(m, g)
        assert a-(2*m+2) == m+2 and 2*(g+3) == 4+2*(g+1)
    print("size, complement, parity and equality with logarithmic gaps", 1000)
