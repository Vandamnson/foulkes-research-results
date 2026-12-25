"""Degree and rank tests for tuple interpolation, exterior lists and row matching."""
from math import comb
from random import Random
rng = Random(415088)
p = 1000000007


def rank(mat):
    pivots = {}
    for row in mat:
        x = [v % p for v in row]
        for i in sorted(pivots):
            if x[i]:
                x = [(u-x[i]*w) % p for u, w in zip(x, pivots[i])]
        z = next((j for j, v in enumerate(x) if v), None)
        if z is not None:
            pivots[z] = [v*pow(x[z], -1, p) % p for v in x]
    return len(pivots)


def directions(d, k):
    # Each fixed l gives k columns, tested separately instead of assembling Q.
    rows = [[pow(i+1, j, p) for j in range(k)] for i in range(d)]
    for h in range(d):
        assert rank([rows[(h+j) % d] for j in range(k)]) == k
        picks = [(h, 0, j) for j in range(1, k)]+[((h+1) % d, 0, 1)]
        for l in (None, h, (h+1) % d):
            mat = [[(1+d*(i == l))*((s == a)*rows[i][b]-(s == b)*rows[i][a])
                    for s in range(k)] for i, a, b in picks]
            assert rank(mat) == k
    return 4*d


def bridge(d):
    eta = [rng.randrange(10**9) for _ in range(d-1)]
    eta.append((-sum(eta)) % d)
    M = rng.randrange(10**12)
    w = eta[:]
    for i in range(d-1):
        n = (w[i]-M-2*(d-1)) % d
        jump = 2*(d-1)+n
        w[i] += d*(d-1)-jump
        w[i+1] += jump
    assert all((v-M) % d == 0 for v in w)
    assert sum(w)-sum(eta) == d*(d-1)**2


def row_match(k):
    tau = sorted((rng.randrange(10**50, 10**55) for _ in range(k)), reverse=True)
    w = rng.randrange(1, 10**12)
    ell, mu = [0]*k, [0]*k
    for i in range(k-2, -1, -1):
        ell[i], j = divmod(tau[i]-tau[i+1], w)
        mu[i] = mu[i+1]+j
    nu = [mu[0]-x for x in reversed(mu)]
    assert [tau[-1]+mu[i]+w*sum(ell[i:]) for i in range(k)] == tau
    assert k*tau[-1]+sum(mu)+sum(nu) == k*(tau[-1]+mu[0])


print("d ranks checked")
for d in (23, 32, 61, 128, 129):
    print(d, sum(directions(d, k) for k in range(2, 10)))
for d in (7, 9, 18, 63, 128, 257, 512):
    for _ in range(200):
        bridge(d)
for k in range(2, 31):
    for _ in range(100):
        row_match(k)
print("1400 normal weight shifts, 2900 first-row complement identities")

count = 0
for d in range(128, 513):
    bits = (d-1).bit_length()
    f = d//32
    assert 2+5*bits <= d and 2+3*bits <= d
    assert 2*f+bits <= d//4 and 2*((d+9)//10) <= d//4
    assert d**5 <= comb(2*d-1, d)
    for r in range(2, 11):
        for k in {2, comb(2*r-1, r)}:
            Q = comb(k, 2)*d*d
            for old in (0, comb(2*r-2, r-1)):
                t = Q-k*d+d-r+old
                assert d <= t <= comb(2*d-2, d-1)
                assert old+Q-t-k*d == -(d-r)
                count += 1
print(count, "reservations and defect shifts, dimensions 128 through 512")
