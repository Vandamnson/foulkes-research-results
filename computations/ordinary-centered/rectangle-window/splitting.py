"""Boundary arithmetic, constructive profile splitting, and a small polarization check."""
from math import isqrt, factorial, prod
assert __debug__


def constants():
    trials = 0
    for q in (*range(1, 101), 10**4, 10**7):
        d = q+1
        for k in (*range(101), 2*q, d*d, 10**15):
            u0 = k+d*d
            b = (10**6*u0)**2
            l = k+13*q+1
            m = max(q*d, k+2*q)
            m += m % 2
            L = 100*u0
            assert L >= m+2*(l-1)+2 and L > k+3*(q+l)-2
            assert b-m >= 6*q+2 and b-13*q >= b//2
            assert (b+k)//2 <= b-q
            j = isqrt(b//2)//100
            assert 10*L <= j and j >= 1000
            w = 6*k+43*q+4
            assert w <= 50*u0
            b0 = (2*d+2)*w
            assert b >= d*b0+d*(d-1)
            assert b-b0 >= max((d-1)*(b0+1), d*(d-1))
            # The tail assignment inequality is tightest at the first
            # subsequent block and with every earlier degree equal to 2.
            assert b+k-2*m <= b-m-2*q
            trials += 1
    print(trials, "sets of boundary parameters, both parities")


def count_bounds():
    for j in (*range(1000, 10001), 10**8, 10**80):
        t = j//10
        assert 10*(j+1)**2 <= 11*j*j
        assert 125*j+1-2*(t+22*j+3) >= 70*j
        assert 70*j >= 6*11*j
        assert 10000*(j+1)**2+t*t <= 40001*j*j
    # e < 3 and J <= 2^J give purely integer checks at the endpoint.
    assert 9*40001*100 < 4*10**7
    assert 2**10*4*10**7 < 6**80
    print("Counting slack checked through J=10000 and at J=10^8, 10^80")


def split(profile):
    M = sum(profile)
    J = isqrt(M)//100
    H = 1000*J
    old = [k for k in profile if k < H]
    blocks = []
    for k in profile:
        n, r = divmod(k, H)
        if n:
            blocks.extend([H]*(n-1)+[H+r])
    assert 9*J <= len(blocks) <= 11*J and H in blocks
    blocks.remove(H)
    used = set(old)
    x = H//8
    while {x, x+1, H-2*x-1} & used:
        x += 1
    assert x <= H//4
    triple = (x, x+1, H-2*x-1)
    assert len(set(triple)) == 3
    used.update(triple)
    y = H//8
    for size in blocks:
        while y in used or size-y in used:
            y += 1
        assert y <= H//4 and y != size-y
        used.add(y)
        used.add(size-y)
        y += 1
    new = used.difference(old)
    assert len(new) == 2*len(blocks)+3
    assert sum(new)+sum(old) == M and {x, x+1} <= new
    print(f"M={M} J={J} length={len(profile)} -> {len(new)+len(old)} "
          f"marker={x},{x+1} retained={len(old)}")


def polarize(degrees, powers):
    # Compute coefficients of (sum t_i z_i)^powers in multiple letters
    # and then specialize all columns to the diagonal.
    def enumerate_parts(n, cap):
        if len(cap) == 1:
            if n <= cap[0]:
                yield (n,)
            return
        for k in range(min(n, cap[0])+1):
            for rest in enumerate_parts(n-k, cap[1:]):
                yield (k,)+rest
    def visit(cap, exponents):
        if not exponents:
            assert sum(cap) == 0
            return 1
        n = exponents[0]
        return sum(factorial(n)//prod(map(factorial, v)) *
                   visit(tuple(a-b for a,b in zip(cap, v)), exponents[1:])
                   for v in enumerate_parts(n, cap))
    assert sum(degrees) == sum(powers)
    return visit(degrees, powers)


if __name__ == "__main__":
    constants()
    count_bounds()
    # A profile at the finite bound with q=1 and K=0. Include duplicate
    # retained degrees, an obstruction to the first marker and a remainder.
    old = [2, 2, 5_000_000, 5_000_002, 29_999_999, 32_000_000]
    split([16*10**12-sum(old)]+old)
    for sizes in ((2,3), (2,3,5), (3,4,5)):
        n = sum(sizes)
        expected = factorial(n)//prod(map(factorial,sizes))
        for a in range(n+1):
            assert polarize(sizes, (a,n-a)) == expected
            assert polarize(sizes, (a,(n-a)//2,(n-a+1)//2)) == expected
        print(sizes, "diagonal scalar", expected, "two alphabets", expected**2)
