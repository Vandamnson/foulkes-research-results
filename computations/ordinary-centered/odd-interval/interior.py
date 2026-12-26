"""Pure odd degrees, parity correction, exact core and cofactor congruences."""
from math import comb
from random import Random


def trial(rng, k, d, growing):
    r = rng.randrange(2, min(d, 6))
    a = 10**15+rng.randrange(10**6)
    a += 1-(a+d) % 2
    b, s = a+d-r, d-1
    c = b+r-2
    H, E = rng.randrange(50), rng.randrange(50)
    n = rng.randrange(0, H+E+1)
    phi = H+rng.randrange(1+k*n)-n
    J = a+rng.randrange(a//3, 3*a//4)
    Delta = 2*a+r*(d-2)+E-J
    # Either the extra empty slot or the unused pure pair changes parity.
    if growing:
        Q = comb(k, 2)*d*d
        th = Q-k*d+(phi-J+b)%2
        assert d <= th <= d+comb(d, 2)*(d-3)
    else:
        th = comb(2*d-3, d-1)
        Q = k*d+(J-b-phi+th)%2
        assert Q <= comb(k, 2)*comb(2*d-1, d)
    f = phi+Q-k*d-th
    x0 = phi+n-H+2*Q-k*d+rng.randrange(10000)
    m0 = (J-b-f)//2
    assert 2*m0 == J-b-f
    free = {i: a//(1000*k*d) for i in range(1, k+1, 2)}
    M = m0-sum(((i-1)//2)*u for i, u in free.items())
    missed = rng.randrange(1000)
    M0 = M-missed
    assert M0 > 0
    free[3] += missed
    assert f+sum((i-1)*u for i, u in free.items())+2*M0 == J-b
    x = x0+sum(i*u for i, u in free.items())
    rho = rng.randrange(1000)
    delta0 = Delta-(Delta+s*rho)%d
    xi = Delta-delta0
    size = J-H-3*M0-rho
    # The actual invariant degrees obey d | (s+2)*M0.
    # Here choose M0 first, then move the residue to the free triple degree.
    res = M0%d
    free[3] += res
    M0 -= res
    size += 3*res
    x += 3*res
    assert size == J-H-3*M0-rho
    assert d*((d-2)+a) == (d-2)*b+J-E+Delta
    start_sites = x0+H-f
    e = (d-2)*start_sites+x0+H-E+xi+sum((d-2+i)*u for i, u in free.items())
    assert start_sites+sum(free.values())+M0+size-x+rho == b
    assert e+(s+2)*M0+s*(size-x+rho)+delta0 == d*c
    # Model the common proper-height widths by d.
    proper = sum(i*d*rng.randrange(40) for i in range(1, k))
    top = size-proper
    assert top > 0
    width, rem = divmod(top, k)
    t = k*width+rem-x
    # mu = (1^rem), complement inside its first-part rectangle.
    u = x+(k-rem if rem else 0)
    assert (t+u)%k == (e+s*t)%d == 0
    ell = (t-(k-1)*u)//k
    assert ell > 0
    assert (e+s*(k-1)*u+s*k*ell)%d == 0


if __name__ == "__main__":
    rng = Random(839021)
    for growing in (False, True):
        for _ in range(5000):
            k = rng.randrange(4, 21)
            d = rng.randint(5, 11) if not growing else rng.randrange(500, 700)
            trial(rng, k, d, growing)
        print("growing", growing, "degree and parity checks", 5000)
