"""Column removals behind (20)-(25) and (28)-(30). No positivity oracle."""
from collections import Counter
from random import Random


def area(x):
    return sum(i*c for i, c in x.items())


def part(x, i):
    return sum(v for j, v in x.items() if i <= j)


def reserve(x, L):
    keep, rest = Counter(), x.copy()
    for i in sorted(x, reverse=True):
        w = min(x[i], L)
        if w:
            keep[i] = w
            rest[i] -= w
            L -= w
    return keep, +rest


def trim(x, a, b, L, M, floor, reverse):
    # Use arbitrary test M to check the arithmetic; this makes no claim
    # that this value of M works for all heights in (21).
    assert floor <= b and area(x) == a*b
    keep, right = reserve(x, L)
    E = area(keep)
    t = min(keep) if sum(keep.values()) == L else 0
    assert E == sum(min(L, part(x, i)) for i in range(1, a+1))
    assert all(i <= t for i in right)
    counts = Counter({i:v//(M*a) for i, v in right.items()})
    reduced = keep+Counter({i:v%(M*a) for i, v in right.items()})
    m, rem = divmod(area(reduced), a)
    assert rem == 0 and m*a <= E+M*a*t*(t+1)//2
    start = m
    for i in sorted(counts, reverse=reverse):
        k = min(counts[i], max(0, (floor-m+M*i-1)//(M*i)))
        m += k*M*i
        reduced[i] += M*a*k
        counts[i] -= k
    assert floor <= m <= b and m*a <= floor*a+M*t*a+E+M*t*t*a
    if start < floor:
        assert m < floor+M*t
    assert area(reduced) == a*m and m+M*area(counts) == b
    assert reduced+Counter({i:M*a*w for i,w in counts.items()}) == x
    assert all(reduced[i] == x[i] for i in x if i > t)
    if m >= L:
        assert area(reserve(reduced, m)[0]) >= E
    return int(start < floor), int(m < b), int(m > floor and start < floor)


def final(a, b, j, r, K, M, rng):
    # A fixed initial segment and a short suffix. All high columns
    # at indices above j span both sides of a^2 in these tests.
    x = Counter({a:3, r+1:5})
    for i in range(1, r+1):
        if i != j:
            x[i] += rng.randrange(a*20, a*a//r if j == 1 else 2*a*a)
    add, rem = divmod(a*b-area(x), j)
    assert add > K*a*a
    x[j] += add
    x[1] += rem
    v = x.copy()
    for i in range(1, r+1):
        R = K*a*a if i == j else a*a
        if x[i] >= R:
            v[i] = R+(x[i]-R)%(M*a)
        assert 0 <= v[i] <= x[i] and (x[i]-v[i])%(M*a) == 0
    m, rem = divmod(area(v), a)
    assert not rem and K*a <= m <= b
    for i in range(1, r+1):
        assert part(v, i) >= min(part(x, i), a*a)
    for i in range(r+1, a+1):
        assert part(v, i) == part(x, i)
    if part(x, 2) < a*a:
        assert v == x or x-v == Counter({1:a*(b-m)})
        return 1
    assert part(v, 2) >= a*a
    return 0


if __name__ == "__main__":
    rng = Random(135731)
    stats = Counter()
    for a in (32, 67, 128, 201, 512):
        for _ in range(45):
            b = rng.randrange(9*a, a*a)
            L = rng.randrange(a, 8*a)
            M = rng.choice((2, 4, 10, 16))
            x = Counter()
            for _ in range(12):
                i = rng.randint(1, a)
                x[i] += rng.randint(0, (a*b-area(x))//(5*i))
            x[1] += a*b-area(x)
            for rev in (False, True):
                for floor in (L, 8*a):
                    restored, removed, over = trim(x, a, b, L, M, floor, rev)
                    stats.update(dict(trials=1, restored=restored, removed=removed, over=over))
    for r in range(3, 9):
        for j in range(1, r+1):
            for M in (2, 6, 18):
                for a in (256, 401, 737):
                    small = final(a, a*a-1, j, r, 12, M, rng)
                    stats.update(dict(last=1, small=small, big=1-small))
    assert min(stats.values()) > 0
    print("Trials, restorations, net removals, overshoots:",
          *(stats[k] for k in ("trials", "restored", "removed", "over")))
    print("Final reductions, second row below a^2, second row at least a^2:",
          *(stats[k] for k in ("last", "small", "big")))
