"""Test the assignment rules independently of the existence of a time list."""
from collections import Counter
from fractions import Fraction as Q
from math import ceil
from random import Random


def groups(u):
    yield 0, 1
    start = 1
    while start <= u:
        size = 1+start//100
        yield start, size
        start += size


def partial_decoder():
    # Use a finite late-stage distribution, including many absent tags.
    rng = Random(1902)
    T, C, k = 2400, 3, 38000
    R, f = 2*k, (Q(1, 5), Q(3, 10), Q(2, 5), Q(1, 10))
    rates = [Q(251, 250)*p+Q(C, T) for p in f]
    # Only the first 420 residues are populated in this test.
    slots = [[] for _ in f]
    place = 4*T
    for x in range(420):
        for s, rate in enumerate(rates):
            delta = ceil(rate*(x+1+T))-len(slots[s])
            slots[s].extend(range(place, place+delta))
            place += delta
        assert place <= Q(102, 100)*x+6*T
    assert 4*T+sum(ceil(v*(R+T)) for v in rates) < 4*k
    encoded, counts = {}, Counter()
    for r, size in groups(570):
        for x in range(420):
            for c in range(r, r+size):
                s = rng.choices(range(4), weights=(2, 3, 4, 1))[0]
                j, offset = divmod(counts[s, r], size)
                counts[s, r] += 1
                p, color = slots[s][j], r+offset
                assert p <= Q(102, 100)*x+6*T
                assert color <= Q(101, 100)*c
                # Ignore unused tags after counting their places.
                if (x+c) % 7 == 0:
                    continue
                assert (p, color) not in encoded
                encoded[p, color] = (x, c)
    assert len(set(encoded.values())) == len(encoded)
    print("late tags recovered =", len(encoded))
    print("largest number of tags at one position =", max(Counter(p for p, _ in encoded).values()))


def cap(D, k):
    return (88*min(D, 2*k))//100 + max(D-1000*k, 0)//100


def rare():
    # Sparse input to early groups whose integer names are large.
    # Test collisions across groups at each single early position.
    count = 0
    for k in (17, 81, 10**4, 10**9):
        for j in (1, 2, 15, 600, 10**5):
            cutoff = 10**6*(k+j)
            gs = list(groups(2*cutoff))
            tags, seen = {}, set()
            for r, size in gs:
                if r < cutoff:
                    continue
                # A complete list would have size*2*k entries before
                # selecting the tags whose clocks belong to this batch.
                old = sorted({(u % (2*k), r+size-1-u) for u in range(31)})
                assert len(old) <= size
                for offset, tag in enumerate(old):
                    p, c = 4*k+j, r+offset
                    assert (p, c) not in tags and tag not in seen
                    tags[p, c] = tag
                    seen.add(tag)
                    assert c >= cutoff and 100*c <= 101*tag[1]
                    assert cap(c, k) >= p and 100*cap(c, k) <= 88*c
            assert tags
            count += len(tags)
    print("early tags recovered =", count)


def geometric():
    # Bound (B) on a rational geometric progression with an inserted
    # initial probability and a separate final probability.
    tail_ratio, batches = Q(), set()
    for J in (150, 400, 1000, 2400):
        f = [Q(9, 10)]
        for _ in range(J-1):
            f.append(f[-1]*10/11)
        f.reverse()
        levels = [Q(0)]+f+[Q(1)]
        prob = [y-x for x, y in zip(levels, levels[1:])]
        assert sum(prob) == 1
        for T in (2, 5, 200, 5000, 10**6):
            early = sorted((p for p in prob if p*T**12 < 1), reverse=True)
            mass = sum((2+i)*p for i, p in enumerate(early))*T**12
            if early:
                batches.add(len(early))
            # 1 + 10/11 + ... = 11. Allow an initial extra term.
            assert mass <= 2+33+110
            tail_ratio = max(tail_ratio, mass)
    print("positive early batch counts tested =", len(batches))
    print("largest scaled mass rounded up =", ceil(tail_ratio))


if __name__ == "__main__":
    partial_decoder()
    rare()
    geometric()
