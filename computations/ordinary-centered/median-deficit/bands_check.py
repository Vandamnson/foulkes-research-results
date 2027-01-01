"""Finite arithmetic and orbit checks for Bands and Orbits.

The reduced tests use arbitrary positive lengths and classes with
the indicated margins. A sparse family also uses the literal large
constants. This does not test the onset of asymptotic statements.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random


def regions(a, H):
    yield (H + 3) // 4, H // 2, H
    r = 2 * H
    while 200 * r <= a:
        yield r, 2 * r, 4 * r
        r *= 2


def bands(a, H, c, values):
    starts = []
    for lo, hi, r4 in regions(a, H):
        n = (hi - lo) // c
        assert n >= 1
        bins = Counter()
        total = 0
        for d, m in values.items():
            if lo <= d < hi:
                total += m
                if d < lo + c * n:
                    bins[(d - lo) // c] += m
        first = 0
        while first < n and bins[first]:
            first += 1
        if first == n:
            first = min(range(n), key=lambda i: bins[i])
        assert bins[first] * r4 <= 12 * c * total
        starts.append(lo + c * first)
    assert len(starts) >= 2
    assert all(not (starts[-1] <= d < starts[-1] + c) for d in values)
    for (_, _, r4), x, y in zip(regions(a, H), starts, starts[1:]):
        assert c <= y-x <= 4*r4
    return starts


def raised(d, starts, c):
    if d < starts[0]:
        return d+c
    for x, y in zip(starts, starts[1:]):
        if x <= d < x+c:
            return d+y-x
    return d



def restored(d, starts, c):
    if d < starts[0]+c:
        return d-c
    for x, y in zip(starts, starts[1:]):
        if y <= d < y+c:
            return d+x-y
    return d


def check_one(a, H, c, values, M):
    assert sum(values.values()) == a-2
    assert sum(m*abs(d-H) for d, m in values.items()) <= a*M
    starts = bands(a, H, c, values)
    images = [raised(d, starts, c) for d in values]
    assert min(images) >= c
    assert len(set(images)) == len(values)
    cost = 0
    for (d, m), out in zip(values.items(), images):
        assert restored(out, starts, c) == d
        assert d <= out
        if d < out:
            assert 100*out < a
        cost += m*(out-d)
    assert cost*H <= 98*c*a*M
    assert 10*cost <= a
    assert min(8*a//10-cost-d for d in images if 100*d < a) > 0
    return len(starts)-1


def check_bands():
    rng = Random(1434)
    counts = Counter()
    moved_layers = Counter()
    for c, residue, nr in product(range(1, 9), range(4), range(3, 7)):
        H = 48*c+residue
        a = 300*(1 << nr)*H
        rs = list(regions(a, H))
        for _ in range(6):
            vals = Counter({0: 3, c-1: 1, 2*c: 3})
            for lo, hi, _ in rs[:-1]:
                if (hi-lo)//c > 470 or rng.randrange(3) == 0:
                    continue
                for first in range(lo, hi-c+1, c):
                    vals[first+rng.randrange(c)] += rng.randint(1, 4)

            for lo, hi, _ in rs:
                for d in (lo-1, lo, hi-1, hi):
                    vals[d] += rng.randrange(1, 4)
            vals[H] += a-2-sum(vals.values())
            M = 1 + sum(m*abs(d-H) for d, m in vals.items())//a
            counts[check_one(a, H, c, vals, M)] += 1
            st = bands(a, H, c, vals)
            moved_layers[sum(any(x <= d < x+c for d in vals) for x in st)] += 1
    print("dyadic cases by number of outer regions", dict(sorted(counts.items())))
    print("occupied intervals moved", dict(sorted(moved_layers.items())))


def high_checks():
    cases = 0
    multiplicities = 0
    outputs = {}
    # A joint histogram in compressed exponent and effective degree.
    q, a, H, R = 200000, 200000, 240, 18
    for u, j, v, shift in product(range(2, 6), range(1, 5), range(-1, 2), (0, 2)):
        D = H+v
        old = Counter({(j, D): u+3, (0, H+1): 10, (2, H+R): 1,
                       (1, H+2*R-1): 1, (0, H+shift): 5})
        interval = range(H+R+2, H+R+12)
        assert not any(d in interval for x, d in old)
        rank = (u, j, D, interval.start, interval.stop)
        seen = 0

        for choice in combinations(interval, u):
            seen += 1
            out = old.copy()
            out[(j, D)] -= u
            donor = q
            for d in choice:
                out[(0, d)] += 1
                donor -= d-D
                assert donor > d
                multiplicities += 1
            assert q-donor < a*3//100
            assert all(out[0, d] == 1 for d in choice)
            # New stabilizer acts on exactly the unselected labels.
            remaining = old.copy()
            remaining[(j, D)] -= u
            assert Counter({k: m for k, m in out.items() if k[1] not in interval}) == remaining
            recovered = tuple(sorted(d for x, d in out if d in interval))
            assert recovered == choice
            repaired = Counter({k: m for k, m in out.items() if k[1] not in interval})
            repaired[j, D] += u
            assert repaired == old
            index = (rank, tuple(sorted(out.items())))
            assert index not in outputs
            outputs[index] = choice
        assert seen == comb(len(interval), u)
        cases += 1
    print("marker profiles", cases, "output orbits", len(outputs),
          "individual shifts", multiplicities)


def literal_checks():
    cases = 0
    for h in (65, 73, 89):
        T = 800
        M = 12
        u = 1000*T
        a = 2**180
        H = 2**h
        R = a//(100*u)
        Lam = 10000*T*(1+M)
        assert Lam < R//1000
        assert H+2*R < a//100
        vals = Counter({0: a//H, 2*H: 1, H+R: 2*u,
                        H+2*R-1: 3*u, H-Lam: u+1})
        vals[H] += a-2-sum(vals.values())

        assert sum(m*abs(d-H) for d, m in vals.items()) <= a*M
        nslots = a*M//R+1
        size = R//nslots
        assert size > u
        assert u*(2*R+Lam)*100 < 3*a
        assert not any(H+R+size <= d < H+R+2*size for d in vals)
        # A whole marker block, represented by only its two endpoints.
        for d in (H+R+size, H+R+2*size-1):
            marker = vals.copy()
            marker[H-Lam] -= u
            marker[d] += u
            check_one(a, H, 50*T, marker, M+1)
            cases += 1
    print("sparse literal endpoint profiles", cases)


if __name__ == "__main__":
    check_bands()
    high_checks()
    literal_checks()
