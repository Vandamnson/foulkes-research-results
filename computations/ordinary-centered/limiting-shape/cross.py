"""Integer tests for the opposite pairs and the width factor in (16)."""
from itertools import combinations, product
from math import prod
from random import Random


def test(mu, w, I):
    global tested, rare, lost, kept, mixed
    m = len(mu)
    u, s = len(I), m-len(I)
    assert 2 <= w <= m//2 and 1 <= u <= s
    J = [j for j in range(m) if j not in I]
    a = [x+m-i-1 for i, x in enumerate(mu)]
    h = mu[w-1]-mu[m-w]
    if h < 4:
        return
    L0 = 1+mu[0]-mu[-1]
    L1 = a[J[0]]-a[J[-1]]-s+2
    assert L1 >= 1
    gaps = [abs(a[i]-a[j]) for i in I for j in J]
    B = sum(4*x >= h for x in gaps)
    assert 6*B >= u*w
    if L0 > 16*m*L1:
        rare += 1
        extreme = max(I, key=lambda i: min(abs(a[i]-a[j]) for j in J))
        assert min(abs(a[extreme]-a[j]) for j in J)*4 >= L0
        if 16*m*L1 < h:
            lost += 1
            assert sum(all(4*abs(a[i]-a[j]) >= h for j in J)
                       for i in I if i != extreme) >= w-1
        else:
            kept += 1
    # Eighth powers clear the fractional exponent in (16).
    assert (prod(gaps)*(16*m*L1)**s)**8 * 4**(u*w) >= (L0**s)**8 * h**(u*w)
    mixed += min(gaps)*4 < h <= max(gaps)*4
    tested += 1


tested = rare = lost = kept = mixed = 0
for m in range(4, 9):
    for w in range(2, m//2+1):
        for u in range(1, m//2+1):
            for I in combinations(range(m), u):
                for low, high in product((0, 3), (8, 97, 10000)):
                    test((high,)*w+(low,)*(m-w), w, I)
                    test((high*10**6,)+(high,)*(w-1)+(low,)*(m-w), w, I)
                    test((high,)*(m-w)+(low,)*w, w, I)

rng = Random(132169)
for m in range(5, 31):
    for trial in range(400):
        w = rng.randint(2, m//2)
        u = rng.randint(1, m//2)
        I = sorted(rng.sample(range(m), u))
        mu = sorted([rng.choice((0, 1, 8, 400, 10**4, 10**8))
                     for _ in range(m)], reverse=True)
        mu[0] *= rng.choice((1, 10**10))
        test(mu, w, I)
assert lost and kept and mixed
print("Splits, including distances on both sides of the cutoff:", tested, mixed)
print("Extreme exponent reserved, small retained range, larger range:",
      rare, lost, kept)
