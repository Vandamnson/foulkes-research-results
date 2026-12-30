"""Exact occupancy calculations for the determinant twist in Appendix A."""
from math import factorial, comb
from fractions import Fraction
from random import Random

rng = Random(244)
fac = [factorial(i) for i in range(80)]


def distribution(w, b):
    # Squared derivative norms divided by the original norm give factorial
    # moments. Convolve the monomial contributions and invert.
    norm = sum(v*v for v in b)
    d = sum(w)
    c = [Fraction(1)]
    for e, y in zip(w, b):
        t = [Fraction(comb(e,j) * y**(2*j), fac[j]) for j in range(e+1)]
        out = [Fraction(0)]*(len(c)+len(t)-1)
        for i, u in enumerate(c):
            for j, v in enumerate(t):
                out[i+j] += u*v
        c = out
    moments = [z*fac[j]**2/norm**j for j,z in enumerate(c)]
    prob = [sum((-1)**(j-i)*comb(j,i)*moments[j]/fac[j] for j in range(i,d+1))
            for i in range(d+1)]
    assert sum(prob) == 1 and min(prob) >= 0
    assert sum(i*u for i,u in enumerate(prob)) == moments[1]
    return prob, moments[1], moments[2] if d >= 2 else 0


def trial(r, k, g):
    high = [[0]*r for i in range(k)]
    low = []
    for j in range(r):
        for i in range(k):
            if rng.randrange(4):
                high[rng.randrange(k)][j] += 1
            else:
                low.append([int(i == j) for i in range(r)])
    v = [rng.randint(1,5) for i in range(g+r)]
    if rng.randrange(3) == 0:
        v[0] = 10**5
    norm = sum(x*x for x in v)
    p = [Fraction(x*x,norm) for x in v[:g]]
    s = sum(p)
    b = v[g:]
    deficit = excess = first = second = 0
    for row in high:
        probs, m1, m2 = distribution([1]*g+row, v)
        deficit += probs[0]
        excess += sum((i-1)*z for i,z in enumerate(probs) if i > 1)
        first += m1
        second += m2
    lower = sum(distribution([0]*g+row,v)[1] for row in low)
    assert first+lower == k
    assert deficit == excess+lower
    assert second <= max(g+sum(row) for row in high)*excess
    pair = sum(u*y for i,u in enumerate(p) for y in p[:i])
    old2 = 0
    for row in high:
        if sum(row) >= 2:
            old2 += distribution(row,b)[2]*(1-s)**2
    assert second == 4*k*pair + 4*s*(k*(1-s)-lower) + old2
    return len(high)+len(low)


checks = 0
for r in range(1,5):
    for k in range(1,5):
        for g in [3,4,6,9,12]:
            checks += trial(r,k,g)
print('occupancy distributions', checks, 'balanced tuples', 4*4*5)
for j in range(1000):
    assert 44*(j+1)+3*j+9-60*(j+1) == -13*j-7
    assert 44*(j+1)+1-50*(j+1) < 0
    assert 44*(j+1)-40*(j+1) > 2
    assert 44*(j+1)-500*(j+1) < 0
print('Haar estimate exponent checks', 1000)
