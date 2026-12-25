"""Finite checks of the capacities, the plane charts and the flag count."""
from itertools import combinations, permutations, product
from math import comb


def G(p):
    return comb(2*p-2, p-1)


def D(p):
    return comb(2*p-1, p)


def B(p):
    return comb(2*p, p+1)


def capacities():
    count = 0
    for p in range(3, 121):
        assert B(p)-G(p) >= p**2
        assert B(p+1)-G(p+1) >= 2*(B(p)-G(p))
        if p >= 4:
            assert D(p)-D(p-1)>p**2
            assert D(p+1)-D(p)>=2*(D(p)-D(p-1))
        strings = [comb(2*p-h-3, p-3) for h in range(p+1)]
        missing = sum(n*((h+1)//2) for h, n in enumerate(strings))
        assert sum(strings) == comb(2*p-2, p)
        assert sum(n*(h+1) for h, n in enumerate(strings)) == D(p)
        assert D(p)-sum(strings) == 2*D(p-1) <= 2*missing
        if p <= 9:
            # Group the actual monomials by exponents outside the pair.
            from collections import Counter
            from itertools import combinations_with_replacement
            grouped = Counter(tuple(i for i in word if i >= 2)
                              for word in combinations_with_replacement(range(p), p))
            assert len(grouped) == sum(strings)
            assert sum(n//2 for n in grouped.values()) == missing
            print("p strings missed", p, len(grouped), missing)
        if p == 3:
            assert missing == 4
        else:
            for k in (2, D(p-1)):
                assert k*(missing-k+1) > p*p-1
        for j in range(2, p):
            L0 = G(j)+j*(p-1)
            L = G(p)+(j-1)*p
            assert L0<L<=B(p)-2*p
            assert 2*L0-(D(p)-D(j)) <= L
            count += 1
    print("capacity pairs", count, "through p=120")


def cyclic():
    count = 0
    for p in range(3, 10):
        for cut in combinations(range(2*p-1), p-1):
            div = (-1,)+cut+(2*p-1,)
            exp = tuple(b-a-1 for a, b in zip(div, div[1:]))
            assert len(exp) == sum(exp) == p
            for step in range(1, p):
                shifted = exp[step:]+exp[:step]
                assert sum(abs(x-y) for x, y in zip(exp, shifted)) != 2
                count += 1
    print("cyclic shifts of monomials", count)


def f(n, cuts):
    ys = (0,)+tuple(sorted(cuts))
    return sum((j-i)*(n-j) for i, j in zip(ys, ys[1:]))


def flags():
    count = 0
    for d in range(2, 9):
        target = 4*d
        for order in permutations(range(1, d+1)):
            current = []
            pairs = set(combinations(range(1, d+1), 2))
            for i in order:
                previous = f(d, current)
                current.append(i)
                charged = {(l, h) for l, h in pairs if l <= i < h}
                assert f(d, current)-previous == len(charged)
                assert f(target, current)-f(d, current) == (target-d)*max(current)
                pairs -= charged
                count += 1
            assert not pairs
    print("ordered flag increments", count)


def binary():
    # Independent weight extraction from the rank-three Weyl numerator
    # specialized to z,1,z^-1 using the three principal factors.
    count = largest = 0
    for u, v in product(range(21), repeat=2):
        n = u+v
        a = [1]+[0]*n
        for l in (1, 1, 2):
            for i in range(l, n+1):
                a[i] += a[i-l]
        for l in (u+1, v+1, n+2):
            for i in range(n, l-1, -1):
                a[i] -= a[i-l]
        for s in range(n+1):
            val = a[n-s]-(a[n-s-1] if s<n else 0)
            positive = sum(abs(x-y)<=s<=x+y and (min(x,y)==0 or s>x+y-2)
                           for x in range(u, -1, -2) for y in range(v, -1, -2))
            assert positive == val
            if s == 3:
                largest = max(largest, val)
            count += 1
    print("binary branching values", count, "largest multiplicity of U_6", largest)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Turn on assertions")
    capacities()
    cyclic()
    flags()
    binary()
