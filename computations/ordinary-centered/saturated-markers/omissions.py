"""Integral checks of the contractions and projections in Sections 4-6."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from wedge import rank

assert __debug__


def parity(x):
    # Z_x is the symbol with the bit set x omitted.
    return 1 - x.bit_count() % 2


@cache
def order(m):
    odd = [x for x in m if parity(x)]
    if len(odd) != len(set(odd)):
        return (), 0
    k = sum(x > y for j, x in enumerate(odd) for y in odd[j+1:])
    return tuple(sorted(m)), (-1)**k


def clean(row):
    return {key: z for key, z in row.items() if z}


def apply(row, bit, cap, partial=False):
    out = Counter()
    for m, coeff in row.items():
        sign = 1
        for j, x in enumerate(m):
            if partial and x == bit:
                out[m[:j]+m[j+1:]] += coeff*sign
            elif not partial and not x & bit and x.bit_count() < cap:
                key, p = order(m[:j]+(x | bit,)+m[j+1:])
                # D_i appends i to the ordered omission list.
                out[key] += p*coeff*sign*(-1)**(x//bit).bit_count()
            if parity(x) and (not partial or parity(bit)):
                sign = -sign
    return clean(out)


def contract(m, d, cap, keep=-1):
    key, coeff = order(m)
    row = {key: coeff} if coeff else {}
    for i in range(d):
        if i != keep:
            row = apply(row, 1 << i, cap)
    return row


def different(row):
    return {m: v for m, v in row.items() if not any((x & 3) == 3 for x in m)}


def same(a, b):
    return a == b or a == {k: -x for k, x in b.items()}


def test(v, s, w):
    cap = v-1
    d = v+s
    cols = []
    samples = []
    for omitted in combinations_with_replacement(range(1, 1 << v), w-1):
        if sum(x.bit_count() for x in omitted)+d > cap*w:
            continue
        old = tuple(x << s for x in omitted)
        if not order(old)[1]:
            continue
        t = contract((0,)+old, d, cap)
        cols.append(t)
        if t and len(samples) < 4:
            samples.append((old, different(t)))
    m, k = rank([c.copy() for c in cols])
    assert (m, k) == rank(map(different, cols))
    nonzero = 0
    for old, expected in samples:
        assert expected
        for i in [s, d-1]:
            triple = 3 | (1 << i)
            for insert in (3, triple):
                y = contract((0, insert)+old, d, cap)
                out = different(apply(y, insert, cap, partial=True))
                assert same(out, expected)
                nonzero += 1
            z = contract((0,3)+old, d, cap)
            out = different(apply(z, triple, cap, partial=True))
            assert same(out, different(contract((0,)+old, d, cap, keep=i)))
            assert same(apply(out, 1 << i, cap), expected)
            nonzero += 1
    print(v, s, w, m, m-k, nonzero, flush=True)
    order.cache_clear()
    return m, m-k, nonzero


print("v s w raw-columns common-rank nonzero-identities")
data = [test(*args) for args in [(5,3,3), (5,4,3), (6,3,2), (6,4,3), (4,3,4)]]
print("totals", *map(sum, zip(*data)))
