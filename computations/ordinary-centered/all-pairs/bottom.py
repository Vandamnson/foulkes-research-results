"""Determinant complements, cubics, one-form estimates and interpolation degrees."""
from math import comb
from itertools import combinations_with_replacement, permutations
from collections import Counter
from random import Random

rng = Random(76421)


def G(d):
    return comb(2*d-2, d-1)


for e in range(1, 9):
    digits = [{i for i in range(e) if i >> j & 1} for j in range((e-1).bit_length())]
    # By symmetry one block is the identity. Every set of surviving matches
    # must give all e letters in both of the exchanged determinants.
    good = []
    for pi in permutations(range(e)):
        if all({pi[i] if i in mask else i for i in range(e)} == set(range(e))
               and {i if i in mask else pi[i] for i in range(e)} == set(range(e))
               for mask in digits):
            good.append(pi)
    assert good == [tuple(range(e))]
    assert len(digits)+1 <= max(2, e)
print("paired blocks through size 8, one relative permutation")

count = 0
for r in range(2, 12):
    for g in (1, 3, 11, 48, 123):
        d = r+g
        for _ in range(100):
            s = d-1
            delta = sorted([rng.randrange(10**25) for x in range(r)], reverse=True)+[0]*g
            u = [delta[i]-delta[i+1] for i in range(r)]
            n = [x//(2*s) for x in u]
            small = [x % (2*s) for x in u]
            large = [2*s*sum(n[i:]) for i in range(d)]
            tail = [sum(small[i:]) for i in range(d)]
            X = sum(2*(d-1-i)*v for i, v in enumerate(n))
            rect = [sum(2*s*v for i, v in enumerate(n) if j < d-1-i)
                    for j in range(d)]
            assert all(x+y == z for x, y, z in zip(large, tail, delta))
            assert rect == [large[0]-x for x in reversed(large)]
            assert X <= large[0] <= delta[0]
            assert s*X+sum(large) == d*large[0]
            assert sum(tail) <= s*r*(r+1)
            count += 1
print(count, "complements and remaining auxiliary sizes")

# Include non-prime moduli. Eigenvalues are represented by their exponents.
maxima = Counter()
tested = 0
mon = tuple(combinations_with_replacement(range(4), 3))
for n in range(2, 23):
    for x in combinations_with_replacement(range(n), 3):
        vals = (0,)+x
        ty = tuple(sorted(Counter(vals).values(), reverse=True))
        if ty == (4,):
            continue
        dim = max(Counter(sum(vals[i] for i in triple) % n for triple in mon).values())
        maxima[ty] = max(maxima[ty], dim)
        assert dim <= {(3, 1): 13, (2, 2): 10, (2, 1, 1): 9, (1, 1, 1, 1): 6}[ty]
        assert 20-dim > 16-sum(v*v for v in ty)
        tested += 1
print(tested, "cubic spectra, maxima", sorted(maxima.items()))

for d in range(5, 120):
    cap = sum(comb(2*d-4-j, d-3)*((j+1)//2) for j in range(d))
    assert 2*cap >= comb(2*d-3, d-2) and cap > d*d-d
    assert G(d)-d*d > G(d-1)-1+(d-1)*(d-2)//2
print("single-form codimensions and exponent comparisons through 119")

for d in (64, 127, 128, 129, 211):
    s = d-1
    assert s >= 2+5*(d-1).bit_length()
    for _ in range(100):
        D = rng.randrange(10**30)
        eta = [rng.randrange(D) for i in range(d)]
        t = 100*(D+d*(d+2))
        t += (sum(eta)-t) % d
        M, residue = divmod(s*t+sum(eta), d)
        assert residue == 0
        v = eta[:]
        for i in range(d-1):
            switches = (v[i]-M-2-3*(s-1)) % s
            shift = 2+3*(s-1)+switches
            v[i] += s*s-shift
            v[i+1] += shift
        assert all((x-M) % s == 0 for x in v)
        # Restore the minor baselines. t here is the full interpolation
        # degree, so leave ample room for t0 below.
        h = s*(d-1)
        t0 = (d+1)*h
        v = [x+s*h for x in v]
        c = max(v)+(M-max(v)) % s
        a = (M-c)//s
        b = [(c-x)//s for x in v]
        assert sum(b)+d*a == t-t0 and min(b) >= 0 and max(b) <= a
print("500 degree d-1 normal weight adjustments")
