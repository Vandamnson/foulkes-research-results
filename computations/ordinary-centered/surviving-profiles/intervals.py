"""Check separated transfers of degree, including a cutoff inside the loss range."""
from itertools import combinations_with_replacement


def weak_parts(n, k):
    if k == 1:
        yield (n,)
        return
    for i in range(n+1):
        for t in weak_parts(n-i, k-1):
            yield (i,)+t


def layers(d, lo, cap):
    return tuple(sum(x >= j for x in d) for j in range(lo+1, cap+1))


def check():
    count = suppressed = 0
    for lo in (1, 3):
        for n in range(1, 4):
            for pivots in combinations_with_replacement(range(lo+1, lo+5), n):
                top = max(pivots)
                for gap in range(2, 9):
                    source = top+gap
                    for moved in range(1, gap):
                        for amounts in weak_parts(moved, n):
                            old = pivots+(source,)
                            new = tuple(x+y for x, y in zip(pivots, amounts))+(source-moved,)
                            assert sum(old) == sum(new)
                            assert min(new) > lo and new[-1] > top
                            assert sum(x*x for x in old) > sum(x*x for x in new)
                            for cap in sorted({top+1, source-1, source+1}):
                                l = layers(old, lo, cap)
                                r = layers(new, lo, cap)
                                assert l < r
                                for weights in (range(len(l), 0, -1),
                                                [2**i for i in reversed(range(len(l)))]):
                                    assert sum((y-x)*w for x, y, w in zip(l, r, weights)) > 0
                                suppressed += (cap < source)
                                count += 1
    print('redirected profiles and cutoffs', count)
    print('cutoffs below the old source', suppressed)

    n = 0
    for r in range(1, 7):
        for c in range(4):
            for k in range(max(1, (r+1)*c), max(1, (r+1)*c)+70):
                # Generate degrees by independent cyclic choices of r distinct labels.
                for width in (r, r+1, r+k//2, k*r):
                    q, e = divmod(r*k, width)
                    values = [q+1]*e+[q]*(width-e)
                    assert sum(values) == r*k and max(values) <= k
                    counts = [e if j == q+1 else width if j <= q else 0
                              for j in range(1, r+2)]
                    assert counts[r] <= k-c
                    assert sum(values[:k-c]) == r*k-sum(max(0, a-k+c) for a in counts[:r])
                    n += 1
    print('top degree sums', n)


if __name__ == '__main__':
    check()
