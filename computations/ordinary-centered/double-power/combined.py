"""Check scalar bounds and the exceptional private-label count in Combined.md."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "last-power"))
from one import surplus, partitions


def levels(K, q):
    n = K + q
    N = n-2
    a = n-1
    assert a*(K-1) + 2*q - 2*(K+1) >= a-1
    assert N*(K-1) >= 2*K
    if K == 2:
        for t in range(3):
            d = 3-t if t < 2 else 2
            assert 2*t + d <= (n-1)*(d-1)
        return 1
    count = 0
    base = 2 if K == 3 else 3
    for t in range(K+1):
        u = K-t
        lo = max(base, u+1)
        assert q+lo-u <= n-1 and 2*t + lo <= (n-1)*(lo-1)
        for d in range(lo, t+1):
            assert 2*t + d <= (n-1)*(d-1)
            e = d-u
            for m in range(1, t//d+1):
                remaining = n-1-m
                assert remaining*(d-1) - 2*(t-m*d) >= (m+1)*d
                if e <= K-2:
                    assert q+e <= remaining and q+e+1 <= n-1
                else:
                    assert m == 1 and t == K and d in (K-1, K)
                count += 1
    return count


def low_support(K, q):
    # One.surplus uses N=K+q-1. Here N=K+q-2.
    base = 2 if K == 3 else 3
    table = {}
    for e in range(1, min(2, K-2)+1):
        for c in range(e+1):
            for kappa in partitions(c, c):
                table[e, kappa] = surplus(K, q-1, e, kappa, base)
    if base == 2:
        assert min(table.values()) >= 0
        return len(table), 0
    if K == 4:
        assert list(table.values()) == [0, -1, 1, 1, -1, 0]
    for r in range(q+1):
        size = q-r+1-2*(r == 0)
        fixed = size % 2 * (-1)**r
        plus = (size+fixed)//2
        minus = size-plus
        delta = int(r <= 1)
        assert min(plus-delta, size-delta) >= 0
        assert min(table[1, ()], table[2, ()], table[2, (1,)]) >= 0
        total = ((plus-delta) * table[2, ()]
                 + (size-delta) * table[2, (1,)]
                 + plus * table[2, (2,)]
                 + minus * table[2, (1, 1)]
                 + int(r == 0) * min(0, table[1, (1,)]))
        assert total >= 0, (K, q, r, table, total)
    return len(table), q+1


def private_count(q):
    # Each outside label specifies a nonempty subset of the q slots.
    # Use every possible incidence multiset before testing private labels.
    bits = [1 << i for i in range(q)]
    total = survivors = 0
    for labels in combinations_with_replacement(range(1, 1 << q), q):
        total += 1
        if any(labels.count(i) > 1 for i in bits):
            continue
        missing = [i for i in bits if i not in labels]
        if any((i | j) not in labels for i, j in combinations(missing, 2)):
            continue
        if any(sum(bool(lab & i) for lab in labels) < 2 for i in bits):
            continue
        assert len(missing) == 2
        expected = ([i for i in bits if i not in missing]
                    + [sum(missing), (1 << q)-1])
        assert list(labels) == sorted(expected)
        survivors += 1
    assert survivors == q*(q-1)//2
    return total, survivors


def run():
    pairs = count = comparisons = grouped = 0
    for K in range(2, 41):
        lower = {2: 5, 3: 6, 4: 4}.get(K, 3)
        for q in sorted(set(range(lower, K+9)) | {3*K}):
            pairs += 1
            count += levels(K, q)
            if K >= 3:
                a, b = low_support(K, q)
                comparisons += a
                grouped += b
    print('K,q pairs', pairs)
    print('simultaneous power extractions', count)
    print('low-support scalar comparisons', comparisons)
    print('grouped two-row checks', grouped)
    print('K=2,q=5 incidence multisets and remaining doubled stars',
          private_count(5))


if __name__ == '__main__':
    run()
