"""Verify One.md by direct hook-content specialization and arithmetic.

Uses the sibling simultaneous-powers calculation. No third-party packages.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'simultaneous-powers'))
from charge import principal, partitions


def truncated(series, contents, t, D):
    # Degree t after individual Dth-power relations and centering.
    assert 2*t-1 <= len(contents)*(D-1)
    data = list(series[:t+1])
    for content in contents:
        shift = content + D
        if shift > t:
            break
        if shift <= 0:
            return 0
        for j in range(t, shift-1, -1):
            data[j] -= data[j-shift]
    return data[t] - (data[t-1] if t else 0)


def surplus(K, q, e, kappa, d0):
    N = K + q - 1
    c = sum(kappa)
    positive, _ = principal((N-c,) + kappa, K-1)
    source = positive[K-1] if positive is not None else 0
    unrestricted, contents = principal((N+1-c,) + kappa, K)
    if unrestricted is None:
        return source
    cost = unrestricted[K]
    for t in range(K+1):
        u = K-t
        if d0 == 3 and u+e <= 2:
            continue
        cost -= truncated(unrestricted, contents, t, u+e+1)
    assert cost >= 0
    if d0 == 2 and K < c+e:
        assert not cost
    return source-cost


def check_strings(K, q, d0):
    n = K + q + 1
    assert 3*K+1 <= (n-1)*K
    assert (K+q)*K+2*q-2*K-2 >= K+q-1
    total = 0
    for t in range(K+1):
        u = K-t
        lo = max(d0, u+1)
        assert lo-u+q <= n-1
        assert 2*t+lo <= (n-1)*(lo-1)
        for d in range(lo, t+1):
            e = d-u
            assert 2*t+d <= (n-1)*(d-1)
            for m in range(1, t//d+1):
                o = n-m-1
                assert o*(d-1)-2*(t-m*d) >= (m+1)*d
                if e < K:
                    assert q+e+1 <= n-1
                    assert q+e <= o
                else:
                    assert e == d == t == K and m == 1
                    assert q+K-1 == o
                total += 1
    return total


def run():
    counts = [0, 0, 0, 0]
    minimum = {}
    for K in range(2, 41):
        for q in range(2, K+7):
            if K < 5 and q < K+2:
                continue
            d0 = 2 if q >= K+2 else 3
            counts[0] += 1
            counts[1] += check_strings(K, q, d0)
            if d0 == 3 and q == 2:
                # The earlier B+2q bound handles this case.
                continue
            table = {}
            for e in range(1, min(2, K-1)+1):
                for c in range(e+1):
                    for tail in partitions(c, c):
                        value = surplus(K, q, e, tail, d0)
                        counts[2] += 1
                        table[e, tail] = value
                        if d0 == 2:
                            assert value >= 0
                        else:
                            key = (min(K,6), e, tail)
                            minimum[key] = min(minimum.get(key, value), value)
            if d0 == 2:
                continue
            expected = [0, -1, 0, 1 if K == 5 else 2,
                        1 if K == 5 else 0, -1]
            assert all(v >= w for v, w in zip(table.values(), expected))
            for r in range(q+1):
                # Full-support weights (q+r-j, j), r<=j<=q.
                # A fixed middle weight has swap sign (-1)^r by det^r.
                size = q-r+1 - (2 if r == 0 else 0)
                fixed = (size % 2)*(-1)**r
                plus, minus = (size+fixed)//2, (size-fixed)//2
                delta = int(r <= 1)
                balance = (table[2, (1,)]*(size-delta)
                           + table[2, (2,)]*plus
                           + table[2, (1,1)]*minus
                           + min(0, table[1, (1,)])*int(r == 0))
                assert balance >= 0, (K, q, r, table, balance)
                counts[3] += 1
    print('K,q pairs', counts[0])
    print('scalar extractions', counts[1])
    print('low-support Specht comparisons', counts[2])
    print('combined two-row bounds', counts[3])
    for key, value in minimum.items():
        print('minimum', key, value)


if __name__ == '__main__':
    run()
