"""Dimension, pivot and exact defect/degree identities."""
from math import comb
from random import Random


def dims(d):
    return tuple(comb(2*d-3+i, d-1) for i in range(4))


def check(d, r, k):
    g = d-r
    A, D, B, C = dims(d)
    a0, d0, b0, c0 = dims(r)
    assert A >= g+a0 and C > c0
    assert D-d0 >= k and k*(A-a0) >= d
    assert comb(k, 2)*(B-b0) >= k*d+A-g and k*(B-b0) >= d
    assert comb(k, 2)*(D-d0) >= k and k*(D-d0) >= 1
    loss = k*(d0-1)+c0-1+2+comb(r, 2)
    surplus = k*(D-k)-(d*d-1)-loss
    assert surplus > 0
    assert 7*d0 <= 2*D and c0 <= D
    if d >= 6:
        assert 3*D > 7*(2+d*d+comb(d-1, 2))
    if d >= 12:
        Q = 3*d*d if k == 3 else d*d+d
        assert Q-3*d+g >= d
        assert Q-3*d+g+min(a0, d) <= d+comb(d, 2)*(d-3)
    return surplus


def trial(rng, k):
    r = rng.randrange(2, 8)
    d = rng.randrange(32, 71)
    g = d-r
    a = rng.randrange(10**7, 10**8)
    a += 1-(a+d) % 2
    b = a+g
    c, s = a+d-2, d-1
    H, E = rng.randrange(400), rng.randrange(400)
    L = rng.randrange(400) if k == 2 else 0
    m = rng.randrange(a//10, a//3)
    p = rng.randrange(dims(r)[0]+1)
    n = rng.randrange(H+L+E, H+L+E+2*d)
    initial = rng.randrange(2*n+1)
    residual = initial+H+L-n
    J = a+residual+2*m-p
    delta = 2*a+r*(d-2)+E-J
    assert delta > 0 and (d-2)*b+J-E+delta == d*c
    singles = a-p-n-m
    gamma = J-3*m-H-L
    assert gamma == singles+initial
    Q = 3*d*d if k == 3 else d*d+d
    theta = Q-3*d+g+p
    assert d <= theta <= d+comb(d, 2)*(d-3)
    h0 = H if k == 2 else 0
    # Add clearing sites, the two wedges and all final contractions.
    base = 2*d*((E+2*(d//32)-1)//(2*(d//32)))
    R = (k+2)*(H+L)+base+k*E+d*rng.randrange(100)
    u0 = initial+R+k*m+2*Q-(d if k == 2 else 0)
    third = L+h0+(m-h0)+d if k == 2 else 0
    u = u0-k*d
    third -= d if k == 2 else 0
    x = u-k*m
    assert x == initial+R+2*Q-3*d
    rows = u+third+H
    assert rows == 3*m+x+H+L
    sites = n+R+h0+(m-h0)+Q+theta
    assert rows-sites == J-b
    assert residual+2*m+dims(d)[0]-g-p-dims(d)[0] == J-b
    rho = rng.randrange(1000)
    chi = gamma-rho
    # Choose sizes satisfying the necessary congruence.
    delta0 = delta-(delta+s*rho) % d
    xi = delta-delta0
    e = (d-2)*sites+rows-E+xi
    assert e+s*(chi-x) == d*c-s*rho-delta0
    assert sites+chi-x+rho == b


if __name__ == "__main__":
    data = [(check(d, r, k), d, r, k) for d in range(5, 90)
            for r in range(2, d) for k in (2, 3)]
    print("dimension tests", len(data), "minimum gain d r k", *min(data))
    rng = Random(7003)
    for k in (2, 3):
        for _ in range(5000):
            trial(rng, k)
        print("k", k, "defect and degree checks", 5000)
