"""Exact cutoffs and rounded vertex allocations for the row label."""
from collections import Counter
from fractions import Fraction as F
from random import Random


def split(q, M):
    assert all(q[i] >= q[i+1] for i in range(len(q)-1)) and min(q) > 0
    assert sum(min(x, M) for x in q) >= 3*M
    # Start by leveling the largest entries, merging one more
    # when the resulting level would be below it.
    for i in range(1, len(q)+1):
        z = F(3*M-sum(q[i:]), i)
        if i == len(q) or z >= q[i]:
            break
    assert 0 < z <= min(M, q[i-1])
    t = [min(F(x), z) for x in q]
    assert sum(t) == 3*M
    a = [M-t[0]]+[x-y for x, y in zip(t, t[1:]+[0])]
    assert sum(a) == M and sum(i*x for i, x in enumerate(a)) == 3*M
    # Pair the mass at j<3 with the mass at h>3.
    out = Counter({(0, 3): a[3]})
    a[3] = 0
    for j in range(3):
        for h in range(4, len(a)):
            cost = min((3-j)*a[j], (h-3)*a[h])
            if cost:
                a[j] -= cost/(3-j)
                a[h] -= cost/(h-3)
                out[j, h-j] += cost/(3-j)+cost/(h-3)
    assert not any(a) and sum(out.values()) == M
    return t, out


def test(q, M, rng):
    t, out = split(q, M)
    raw, used = [F(0)]*len(q), [F(0)]*len(q)
    actual = cost = 0
    for (j, l), a in out.items():
        # Only divisibility matters for testing the rounding step.
        n = rng.randrange(1, 20)*l
        take = (a//n)*n
        actual += take
        cost += n
        for i in range(j+l):
            w = F(1) if i < j else F(3-j, l)
            raw[i] += a*w
            used[i] += take*w
    assert raw == t and all(x.denominator == 1 for x in used)
    assert 0 <= M-actual <= cost
    assert sum(used) == 3*actual
    for i in range(len(q)):
        j = i+1
        assert 0 <= used[i]-sum(used[j:j+1]) <= t[i]-sum(t[j:j+1])
    res = [x-y for x, y in zip(q, used)]
    assert res == sorted(res, reverse=True) and min(res) >= 0
    return len(out)


if __name__ == "__main__":
    rng = Random(35061)
    count = maximum = 0
    seen = set()
    for k in (4, 5, 6, 12, 20, 30, 60):
        for _ in range(220):
            M = rng.randint(2000, 8000)
            q = sorted((rng.randrange(1, 2*M) for _ in range(k)), reverse=True)
            if sum(min(x, M) for x in q) < 3*M:
                continue
            seen.add(min(3, sum(x >= M for x in q)))
            maximum = max(maximum, test(q, M, rng))
            count += 1
        # Include all supports of the nonintegral vertices,
        # at grid points in which all K rows stay positive.
        for j in range(3):
            for l in range(4-j, k-j+1):
                M = 101*l
                q = [2*M]*j+[101*(3-j)]*l+[1]*(k-j-l)
                test(q, M, rng)
                count += 1
    assert seen == set(range(4))
    print("cutoff cases", sorted(seen))
    print("exact allocations", count, "maximum vertex count", maximum)
