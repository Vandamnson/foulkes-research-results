"""Exact binary polarization ranks and single-alphabet exchange eigenvectors."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from math import comb, gcd
from functools import reduce


def exchange(k, s, i):
    # Expand the highest vector in the number of x_2 and z_2 letters.
    before = {(j, i - j): (-1)**j * comb(i, j) for j in range(i + 1)}
    after = Counter()
    for (j, z2), coef in before.items():
        for new in range(s + 1):
            after[j + z2 - new, new] += (
                coef * comb(j, new) * comb(k - j, s - new))
    # Clear binom(k,s) from the polynomial compression.
    scalar = (-1)**i * comb(k - i, s - i)
    assert scalar * comb(k, i) == (-1)**i * comb(s, i) * comb(k, s)
    assert all(after[key] == scalar * before.get(key, 0)
               for key in after.keys() | before.keys())
    return scalar


def rank(columns):
    """Sparse column elimination over Q with primitive integer vectors."""
    basis = {}
    for col in columns:
        while col:
            pivot = min(col)
            if pivot not in basis:
                basis[pivot] = col
                break
            old = basis[pivot]
            a, b = old[pivot], col[pivot]
            col = {i: a * col.get(i, 0) - b * old.get(i, 0)
                   for i in col.keys() | old.keys()}
            g = reduce(gcd, col.values(), 0)
            col = {i: x // g for i, x in col.items() if x}
    return len(basis)


def split(k, s):
    return [[(j, comb(i, j) * comb(k-i, s-j))
             for j in range(max(0, s-k+i), min(i, s)+1)]
            for i in range(k+1)]


def ranks(k, s, c, times=1):
    # Compute the actual map in the commutative monomial basis, so a
    # repeated new pair is multiplied into the old monomial just once.
    assert k >= times*s
    by_weight = defaultdict(list)
    tables = [split(k-v*s, s) for v in range(times)]
    small = list(product(range(s+1), repeat=2))
    for parts in combinations_with_replacement(small, c):
        wt = tuple(sum(x[i] for x in parts) for i in (0, 1))
        for u, v in product(range(k+1), repeat=2):
            image = {(u, v, parts): 1}
            for tab in tables:
                out = Counter()
                for (a, b, old), val in image.items():
                    for (i, x), (j, y) in product(tab[a], tab[b]):
                        new = tuple(sorted(old + ((i, j),)))
                        out[a-i, b-j, new] += val*x*y
                image = out
            by_weight[wt[0]+u, wt[1]+v].append(dict(image))
    dim = sum(map(len, by_weight.values()))
    assert dim == (k+1)**2 * comb(len(small)+c-1, c)
    got = sum(rank(group) for group in by_weight.values())
    if all(k-j*s > (c+j)*s for j in range(times)):
        assert got == dim
    if k == s and c == 1:
        assert got < dim
    print(k, s, c, times, dim, got, dim-got)


if __name__ == '__main__':
    checks = 0
    for k in range(1, 26):
        for s in range(1, k+1):
            vals = [exchange(k, s, i) for i in range(s+1)]
            checks += len(vals)
            assert min(vals)*max(vals)*k == -s*comb(k, s)**2
    print('binary highest vectors checked:', checks)
    print('k s old copies_added domain rank nullity')
    for args in ((1, 1, 1), (2, 2, 1), (2, 1, 2), (4, 2, 2),
                 (3, 1, 2), (5, 2, 2), (7, 2, 3), (7, 2, 1, 2),
                 (9, 2, 0, 3), (10, 1, 2, 4)):
        ranks(*args)
