"""Compare hook expansions with independent ordinary character calculations."""
from collections import Counter
from math import comb
from pathlib import Path
import sys
from witnesses import choose, rows, divide, numerator
from neighbor import U, G, genuine, plus, times

root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / 'polarized-quotient'))
sys.path.insert(0, str(root / 'root-contraction'))
from mixed import coefficient
from involution import direct, partial, coeff


def value(t, x, k, d, check=False):
    total = ()
    block = ()
    for j, gs, v in rows(t, x, k, d):
        f = numerator(gs, v)
        if check:
            if t == 10 and x == 2 and j <= 2:
                block = plus(block, f)
                if j == 2:
                    assert genuine(divide(block))
            else:
                assert genuine(divide(f)), (t, x, k, d, j)
        total = plus(total, f)
    return divide(total)


def check(a, d, k, counts):
    b, x = a+d, a-k
    nu = (3,) + (1,)*(k-1)
    t = choose(x, k, d)
    v = value(t, x, k, d, True)
    assert genuine(v)
    first = a + comb(k-1, 2)
    assert len(v) == a*b - k - 2 - 2*first + 1 and v[0] == 1
    counts['selected formula and first difference'] += 1
    counts[f'table {t:02} selected'] += 1
    if a <= 10 and d <= 8:
        for s in range(1, 9):
            assert v == value(s, x, k, d)
            counts['general expansions'] += 1
    if a <= 11 and d <= 8:
        # The direct routine returns the weight list starting at B=0.
        raw = plus(direct(b, a, nu), direct(a, b, nu), -1)
        assert raw == v, (a, k, d)
        counts['transverse involution'] += 1
        counts['dominant top pairs by involution'] += (a*b-k-2)//2 - 2
    if a <= 7 and b <= 10 and k <= 4:
        for B in range(3, (a*b-k-2)//2 + 1):
            delta = coefficient(b, a, (B,)+nu) - coefficient(a, b, (B,)+nu)
            i = B-first
            assert delta == (v[i] - (v[i-1] if i else 0) if i >= 0 else 0)
            counts['full Weyl comparisons'] += 1


if __name__ == '__main__':
    counts = Counter()
    for a in range(4, 14):
        for d in range(1, 12):
            for k in range(2, a-1):
                check(a, d, k, counts)
            coeff.cache_clear()
            partial.cache_clear()
    for key, val in sorted(counts.items()):
        print(key, val)
