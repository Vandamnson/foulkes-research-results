"""Integer certificates for the remaining small odd gaps.

Every term of the signed shuffle sum is evaluated in the prime field.
A nonzero result certifies that the integral polynomial is nonzero over C.
"""
from functools import cache
from itertools import combinations
from math import isqrt

MOD = 1_000_003


def strict(total, cap):
    if not total:
        yield ()
    for j in range(min(cap, total), 0, -1):
        for tail in strict(total - j, j - 1):
            yield (j,) + tail


def det(rows):
    value = 1
    n = len(rows)
    for i in range(n):
        if not rows[i][i]:
            j = next((k for k in range(i+1, n) if rows[k][i]), None)
            if j is None:
                return 0
            rows[i], rows[j] = rows[j], rows[i]
            value = -value
        row = rows[i]
        value = value * row[i] % MOD
        inverse = pow(row[i], -1, MOD)
        for j in range(i+1, n):
            target = rows[j]
            scale = inverse * target[i] % MOD
            for k in range(i+1, n):
                target[k] = (target[k] - scale * row[k]) % MOD
    return value


def parts(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask -= bit


def random_points(n, height):
    # A fixed integer recurrence for reproducibility.
    seed = 13
    cols = {}
    for i in range(n):
        col = []
        for _ in range(height):
            seed = seed * 48271 % 2147483647
            col.append(seed % MOD)
        cols[1 << i] = col
    return cols


def check(g, a):
    assert (g, a) in ((3, 4), (3, 8), (5, 6), (5, 8), (5, 12), (5, 14))
    b = a + g
    cols = random_points(b, 2*g+1)
    bits = list(cols)
    full = (1 << b)-1
    X = {i:v[:g] for i,v in cols.items()}
    Y = {i:v[g:] for i,v in cols.items()}
    minor = {sum(B):det([X[j].copy() for j in B])
             for B in combinations(bits, g)}
    assert 0 not in minor.values()

    @cache
    def single(mask):
        assert mask.bit_count() == g+1
        value = 1
        for i in parts(mask):
            value = value * minor[mask ^ i] % MOD
        return value

    @cache
    def double(mask):
        assert g == 5 and mask.bit_count() == 8
        t = list(parts(mask))
        total = 0
        for rest in combinations(t[1:], 3):
            S = t[0] + sum(rest)
            T = mask ^ S
            prod = 1
            for i in parts(S):
                prod = prod * minor[T | i] % MOD
            for i in parts(T):
                prod = prod * minor[S | i] % MOD
            total += prod
        return total % MOD

    def rectangle(mask):
        if a == g+1:
            return single(mask)
        if (g, a) == (5, 8):
            return double(mask)
        second = double if a == 14 else single
        assert (g, a) in ((3, 8), (5, 12), (5, 14))
        total = 0
        for S in combinations(parts(mask), g+1):
            p = sum(S)
            total += single(p) * second(mask ^ p)
        return total % MOD

    lists = {alpha:[(i,j) for i,d in enumerate(alpha) for j in range(i,i+d)]
             for alpha in strict(a, min(g+1,a-1)) if alpha[0] in (g, g+1)}
    values = dict.fromkeys(lists, 0)
    assert values
    for B, delta in minor.items():
        A = full ^ B
        slots = list(parts(B))
        sign = (-1)**(sum(v.bit_length()-1 for v in slots) - g*(g-1)//2)
        factor = sign * pow(delta, g+2, MOD) * rectangle(A) % MOD
        corrected = []
        inverse = pow(delta, -1, MOD)
        for j in parts(A):
            # Cramer's rule with sorted minors. Count adjacent interchanges.
            u = []
            for i in slots:
                lo, hi = sorted((i, j))
                swaps = (B & (hi - 2*lo)).bit_count()
                u.append((-1)**swaps * minor[(B ^ i) | j] * inverse % MOD)
            assert all(sum(X[i][k]*c for i,c in zip(slots,u)) % MOD == X[j][k]
                       for k in range(g))
            corrected.append([(t-sum(Y[i][k]*c for i,c in zip(slots,u))) % MOD
                              for k,t in enumerate(Y[j])])
        for alpha, pairs in lists.items():
            z = det([[v[i]*v[j] % MOD for i,j in pairs] for v in corrected])
            values[alpha] = (values[alpha] + factor * z) % MOD
    print('g', g, 'a', a, 'shuffles', len(minor), 'residues', values)
    assert all(values.values())
    single.cache_clear()
    double.cache_clear()
    return len(lists)


if __name__ == '__main__':
    assert all(MOD % i for i in range(2, isqrt(MOD)+1))
    count = sum(check(g, a) for g, a in [(3,4), (3,8), (5,6), (5,8), (5,12), (5,14)])
    print('strict labels', count)
