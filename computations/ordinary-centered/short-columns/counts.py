"""Column counts, marker costs, and an asymptotic family with positive source."""
from itertools import combinations_with_replacement
from math import isqrt
from fractions import Fraction


def counts(d, tau, E):
    k = sum(x >= d for x in tau)
    s = sum(tau[k:])
    H = sum(min(d, x) for x in tau)
    assert H == d*k+s
    assert H <= d*len(tau)
    assert H == sum(sum(x > i for x in tau) for i in range(d))
    e = [E//d+(j < E % d) for j in range(d)]
    h = [s//d+(j < s % d) for j in range(d)]
    f = [k+x+2*y for x, y in zip(e, h)]
    assert sum(f) == d*k+E+2*s
    A = 8*(d+1)*(1+max(f))
    l = [(A-(d-1)*v+d-3)//(d-2) for v in f]
    m = [(d-1)*x+(d-2)*y for x, y in zip(f, l)]
    assert min(m) >= A and max(m) < A+d
    # True column degrees, the separate last letters and the determinant twist.
    added = E+2*s+d*k+sum(l)
    assert sum(k+z for z in m)+sum(l)-k*d == (d-1)*added
    assert added <= 100*(d+E+H)


def family(d):
    i = 2*(1+isqrt(d-1))
    L = 1 << (d*d)
    a = (i+1)*L-2*(d-1)
    b, c = a+d-2, a+d-1
    assert c % 2 == 0 and i >= 10 and L > i and a-3-L >= 0
    assert c+L+(c+i)*L+c*(a-3-L) == a*b
    u, v = (L-d+1)//2, (d-1)//2
    assert min(u, v) >= 0 and 2*(u+v) == L
    assert 2*u+4*v == L+d-1
    q = (i+1)*L-2*(2*u+4*v)
    X = a-L-1
    assert q >= 1 and q+L+1-2 == X >= 8*L-1
    assert d*i+L-i == L+(d-1)*i
    print("d", d, "i", i, "bits of a", a.bit_length(), "H/a dL/a",
          *(format(float(Fraction(v, a)), ".8g") for v in (L+(d-1)*i, d*L)))


if __name__ == "__main__":
    tests = 0
    for d in range(3, 9):
        for n in range(6):
            for seq in combinations_with_replacement(range(1, 11), n):
                counts(d, seq[::-1], (n+3)*d+sum(seq))
                tests += 1
    print(tests, "profiles and column degree checks")
    for d in [25, 101, 401, 1001]:
        family(d)
