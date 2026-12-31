"""Exact cubic plethysm coefficients by Newton identities and the Weyl alternant.

Uses only the standard library. Run with Python 3.10+.
"""
from functools import cache
from itertools import combinations_with_replacement


@cache
def triples(d):
    return tuple(combinations_with_replacement(range(d), 3))


@cache
def coeff(lam):
    """Return [s_lam] h_m[h_3] in stable rank for m = |lam|/3."""
    if not lam:
        return 1
    m, rem = divmod(sum(lam), 3)
    assert rem == 0
    d = len(lam)
    if d > m:  # Pieri for (Sym^3 V)^(tensor m)
        return 0
    shifted = tuple(x + d - 1 - i for i, x in enumerate(lam))
    out = 0
    for r in range(1, m + 1):
        for i, j, k in triples(d):
            if shifted[k] < r:
                continue
            beta = list(shifted)
            beta[i] -= r
            beta[j] -= r
            beta[k] -= r
            if beta[i] < 0 or beta[j] < 0 or beta[k] < 0 or len(set(beta)) < d:
                continue
            # Only a decreased entry can be the left member of an inversion.
            sign = 1
            for t in {i, j, k}:
                for u in range(t + 1, d):
                    if beta[u] > beta[t]:
                        sign = -sign
            gamma = sorted(beta, reverse=True)
            mu = tuple(z for t, x in enumerate(gamma) if (z := x - d + 1 + t) > 0)
            out += sign * coeff(mu)
    assert out % m == 0 and out >= 0, (lam, out, m)
    return out // m


def label(columns, offset=0):
    m = 2 * sum(columns) + offset
    head = {0: (m, m), 2: (m + 2, m), 4: (m + 2, m + 2)}[offset]
    tail = tuple(2 * sum(h >= i for h in columns)
                 for i in range(1, max(columns, default=0) + 1))
    return tuple(v for v in head if v) + tail


def partitions(size, largest):
    if size == 0:
        yield ()
    for h in range(1, min(size, largest) + 1):
        for rest in partitions(size - h, h):
            yield (h,) + rest


if __name__ == '__main__':
    print('Columns / multiplicities at offsets 0, 2, 4')
    small = {
        (): (1, 1, 1), (1,): (0, 1, 1), (2,): (0, 2, 1),
        (1, 1): (1, 2, 2), (2, 1): (1, 6, 4), (2, 2): (2, 8, 5),
    }
    for columns, expected in small.items():
        result = tuple(coeff(label(columns, b)) for b in (0, 2, 4))
        assert result == expected
        print(columns, result)
    heights = list(range(3, 11))
    tall = [coeff(label((h,), 0)) for h in heights]
    print('Single heights 3..10, offset 0:', tall)
    assert min(tall) > 0
    count = 0
    for size in range(8):
        for columns in partitions(size, size):
            for offset in (2, 4):
                lam = label(columns, offset)
                assert coeff(lam) > 0, lam
                count += 1
    print('Positive for both requested labels for every |tau| <= 7:', count, 'checks.')
    print('PASS')
