"""Test the weight bookkeeping with compressed multisets of column pairs."""
from collections import Counter
from math import comb
from random import Random

assert __debug__


def weight(c):
    return 2*sum(t*k for t, k in c.items())


def width(c):
    return 2*sum(c.values())


def trial(p, e, pairs, cutoff, large):
    d = p+1
    b = 2*p-e+weight(pairs)
    a = b-p+1
    assert b % 2 == 0 and a > max(pairs)
    assert b+2-e >= width(pairs)
    rest, removed = Counter(), Counter()
    for t, k in pairs.items():
        assert t > 0 and k > 0
        rest[t] = k % d if t < cutoff else k
        if k > rest[t]:
            removed[t] = k-rest[t]
    assert width(rest) * cutoff <= weight(rest) + 2*d*cutoff**2
    restored = 0
    chosen = 0
    if weight(rest) < large:
        chosen = max(removed, key=lambda i: i * removed[i])
        rest[chosen] += removed.pop(chosen)
        while weight(rest)-width(rest) < 2*e-2*p-2:
            key = next(i for i, count in removed.items() if i > 1 and count)
            removed[key] -= d
            rest[key] += d
            restored += 1
        assert restored <= 2*e
    n = 2*p-e+weight(rest)
    assert n+weight(removed) == b
    assert n+2-e >= width(rest)
    assert rest+removed == pairs
    for t, count in removed.items():
        assert count % d == 0
        assert 2*d*((p+t)+p*(t-1)) == 2*d*t*d
    r = p+chosen
    tail = Counter({i-chosen: c for i, c in rest.items() if i > chosen})
    end = (n+2-e if not chosen else
           2*sum(v for t, v in rest.items() if t >= chosen))
    gsize = p*(n+2)-e+weight(rest)-weight(tail)
    assert end >= width(tail)
    assert gsize+weight(tail) == n*d
    k = weight(tail)//2
    f, s = (0, k) if chosen else divmod(k, 2*r)
    shift = 2*(d-2)*f + 2*d*r*width(tail)
    assert (gsize-r*shift-(d-2)*s) % d == 0
    assert gsize-r*shift-(d-2)*s == d*(n-k-2*r*r*width(tail))
    if cutoff == p**10:
        assert r <= comb(2*d, d)//2
        assert not f or r <= comb(2*d-4, d-2)//2
        # A model exponent, not a bound on the analytic lemma.
        assert end-shift-(d-2)*s >= (r+d)**100
    return int(chosen > 0), int(restored > 0)


if __name__ == "__main__":
    rng = Random(278)
    trials = small = repairs = 0
    for p in range(4, 17):
        for _ in range(120):
            pairs = Counter({i: rng.randrange(1, 50) for i in rng.sample(range(1, 30), 6)})
            pairs[rng.randrange(1, 8)] += 10000
            e = 2*rng.randrange(0, 5*p)
            if weight(pairs)-width(pairs) < 2*e-2*p-2:
                continue
            x, y = trial(p, e, pairs, 8, rng.choice([200, 10000]))
            trials += 1
            small += x
            repairs += y
    print("rescaled trials", trials, "with dominant short height", small)
    stress = 0
    for p in (64, 80, 128, 180):
        t, m = p**10, p**2400
        for pairs in ({1: m, 2: 6*(p+1)}, {t-1: m, t+1: 4},
                      {t+5: m, 2: m}, {2: m, 3: 1, m: 1}):
            x, y = trial(p, 2*p+6, Counter(pairs), t, p**150)
            repairs += y
            stress += 1
    print("large integer trials", stress, "order repairs across both tests", repairs)
    assert 0 < small < trials and repairs >= 4
