"""Check the two row degrees, congruences and changes in defect."""
from math import comb
from random import Random


def sample(rng, growing):
    d = rng.randint(78, 160) if growing else rng.randint(5, 13)
    r = rng.randint(2, min(4, d-1))
    k = rng.randint(4, 20)
    ell = k-2
    s = d-1
    a = 10**10 + rng.randrange(2000)
    a += 1-(a+d) % 2
    g, b, c = d-r, a+d-r, a+d-2
    m = rng.randrange(a//8, a//3)
    H, L, E = [rng.randrange(250) for _ in range(3)]
    p = rng.randint(0, comb(2*r-3, r-1))
    q = rng.randint(0, comb(k, 2)*comb(2*r-1, r)) if growing else 0
    qZ = rng.randint(0, 2*q)
    n = rng.randint(H+E+L, H+E+L+200)
    u = rng.randint(0, 2*n)
    phi = L+H+u-n
    J = a+phi+2*m+q-p
    Delta = 2*a+r*(d-2)+E-J
    assert Delta >= 0 and (d-2)*b+J-E+Delta == d*c
    mm = m+qZ
    Z = mm+L
    gamma = J-H-Z-2*mm
    rho = rng.randrange(a//25)
    chi = gamma-rho
    delta0 = Delta-(Delta+s*rho)%d
    xi = Delta-delta0
    assert delta0 >= 0

    def core(x, v):
        sites = b+x+2*mm+v+H-J
        rows = x+2*(v-L)+v+H
        assert rows-sites == J-b+2*(v-L-mm)
        return (d-2)*sites+rows-E+xi

    if growing:
        Q = d*d+ell*d
        empty = Q-k*d+g+p-q+2*qZ
        assert d <= empty <= d+comb(d, 2)*(d-3)
        v = L+ell*H
        assert phi+2*ell*H+Q-k*d-empty == J-b+2*(v-L-mm)
        R = 4*(H+L)+2*d*((E+2*(d//32)-1)//(2*(d//32)))+2*E+d
        raw = u+R+2*ell*H+2*d*d+ell*d-2*d
        x0 = raw-2*(v-L)
        sites = n+R+ell*H+Q+empty
        assert sites == b+x0+2*mm+v+H-J
        assert core(x0, v) == (d-2)*sites+raw+v+H-E+xi
        zz = rng.randrange(10000)
        zz += core(x0+zz, Z) % d
        assert core(x0+zz, Z) % d == 0
        assert core(x0+zz, v)+(s+2)*(Z-v) == core(x0+zz, Z)
        assert (s*(chi-x0-zz)) % d == 0
    else:
        a0 = ell*(L+H)-L
        assert a0 >= 0 and m-a0 >= 0
        assert L+a0+m-a0 == Z
        assert phi+2*a0+2*(m-a0)-g-p == J-b
    assert core(chi, Z) == d*c-s*rho-delta0
    assert core(gamma, Z)+delta0 == d*c
    assert b+gamma+2*mm+Z+H-J == b


if __name__ == "__main__":
    rng = Random(2150)
    for growing in (False, True):
        for _ in range(10000):
            sample(rng, growing)
        print("growing", growing, "exact boundary degrees", 10000)
