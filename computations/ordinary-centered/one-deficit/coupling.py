"""Exact nonvanishing certificates for the induction in Section 4."""
from functools import cache
from math import comb, factorial


def parts(total, length, cap):
    """Nonincreasing, padded to the requested length."""
    if total == 0:
        yield (0,)*length
    elif length:
        for first in range(min(cap, total), (total-1)//length, -1):
            for tail in parts(total-first, length-1, first):
                yield (first,)+tail


def coefficient(d, h, e, g, k):
    return sum((-1)**i * comb(d, k-i)*comb(h, i)*comb(e, i)*comb(g, k-i)
               * factorial(i)*factorial(k-i) for i in range(k+1))


@cache
def merge(left, right):
    d, h = left
    e, g = right
    return tuple((d+e-k, h+g-k) for k in range(min(d+h, e+g, d+e, h+g)+1)
                 if coefficient(d, h, e, g, k))


@cache
def reachable(columns):
    if not columns:
        return frozenset([(0, 0)])
    return frozenset(result for prev in reachable(columns[:-1])
                     for result in merge(prev, columns[-1]))


def profiles(b, n):
    m = b-n
    for t in range(b+1):
        for u in parts(t, m, b-2):
            for v in parts(b-t, n-m, b-1):
                yield tuple((1, h) for h in reversed(v))+tuple((2, h) for h in reversed(u))


def main():
    if not __debug__:
        raise SystemExit('Turn on Python assertions')
    for b in (8, 10, 12, 14, 16, 18, 20):
        counts, failed = [], []
        for n in range(b//2, b+1):
            count = 0
            for columns in profiles(b, n):
                assert len(columns) == n and max(d+h for d, h in columns) <= b
                assert sum(d for d, h in columns) == sum(h for d, h in columns) == b
                if (0, 0) not in reachable(columns):
                    failed.append(columns)
                count += 1
            counts.append(count)
        expected = [((2, 1), (2, 1), (2, 1), (2, 5))] if b == 8 else []
        assert failed == expected, (b, failed)
        print("b", b, "profiles by dimension", counts, "total", sum(counts),
              "without scalar", len(failed), flush=True)
        reachable.cache_clear()


if __name__ == "__main__":
    main()
