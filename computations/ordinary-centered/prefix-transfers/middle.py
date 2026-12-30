"""Check the floor estimates and the changed numerical hypotheses of Area.md."""
from math import isqrt
from random import Random


def ceil_root(n, d):
    return 1 + isqrt((n-1)//d)


def endpoints(a):
    L, s = a//14, a//2**36
    c, p, M = L//4, L//17, a+s
    assert p == a//238 and L > 4*10**9 and s*10**8 < L
    assert (a//50000)*4000 >= L
    assert (a+s)*1000 < 14001*L
    assert 5*(c+1) <= M
    # Uniform area, lower and upper height ranges.
    d = a*a//10000
    P = d//(c+1)
    assert P*12 <= L and d+M <= (L-P-3*L//4-2)*c
    p_area = ceil_root(d-a-1, 3)
    A = (3*L)//4+2-s
    assert A >= 9*p_area and A-s+1 >= 6*p_area
    # Uniform prefix, including the final step before changing ranges.
    assert a+1+p*(3*p+1) < (p+1)*(c+1)
    h = (53*L)//100
    assert a+3*p*max(h, p+1)-2*p+M <= (L-p-h-2)*c
    A = h+2-s
    assert A >= 9*p+6 and A-s+1 >= 6*p+3
    # Variable prefix and worst losses in counting.
    u, h, D = L//12, 3*L//4, c
    assert max(u, h)*(L//20)+M <= (L-u-h-1)*c
    assert D >= 3*u and (D-u)*(3*L-16-8*u) > 16*u*D
    # Endpoints of the donor and transfer tests for changed C.
    assert a+1-10*L > 4*L
    assert (5*L+1-s)*100 > 499*L and (6*L-1+s)*100 < 601*L
    assert 8*(s-1) < L-8
    assert 1000*s <= a//50000-s-1


def koszul(M, H, power, labels, degree):
    # F (7), cleared denominators.
    r = power
    assert r > H and r >= 2 and 1000*H <= r-1
    assert ((r-1+2*H)*(r+H+labels-2)+2*(r-1+H)*(degree-1)
            < M*(r-1))


def transfers(a, kind, rng):
    L = a//14
    c, P = L//4, L//12
    s = rng.choice([1, a//2**36, rng.randint(1, a//2**36)])
    gap = rng.choice([s, 1, rng.randint(1, s)])
    step = rng.choice([0, gap-1, rng.randrange(gap)])
    i, N, M = a+gap-step, a+step+1, a+s
    H, delta = M-i, i-N
    # Ranges include all relevant endpoint values. They may test profiles
    # larger than those occurring in a genuine Schur multiplicity.
    lower = a//50000
    if kind == 'A':
        ell = rng.choice([L, N-1, rng.randint(L, N-1)])
        j = rng.choice([ell, N-1, rng.randint(ell, N-1)])
    else:
        ell = rng.choice([lower, L-1, rng.randint(lower, L-1)])
        if kind == 'B':
            j = rng.choice([4*L, N-1, rng.randint(4*L, N-1)])
        else:
            j = rng.choice([ell+1, 4*L-1, rng.randint(ell+1, 4*L-1)])
    k = j-ell
    if kind == 'small':
        x, r = j+delta, ell+delta
        assert 3 <= x <= i-1 and r*5000 > L
        assert x > c or j+2 <= L
        koszul(M, H, r, ell, x)
        return
    p = {'A': 0, 'B': L, 'C': 5*L}[kind]
    t = N-ell-p-int(kind != 'C')
    r = i-t
    assert 0 <= t and N-t > L
    if kind != 'C':
        R = j+delta+1-p
        assert 8*R > 7*L and R <= i
        if kind == 'B':
            assert k-2*p > L
        lo, hi = (c+1, 5*L//8) if R <= 2*L else (5*L//8+1, L)
    else:
        R = j+delta+i-p
        lo, hi = 33*L//8+1, 9*L//2
        assert i-2*p > ell
    for y in (lo, hi, rng.randint(lo, hi)):
        x = R-y
        assert min(x, y) > c and max(x+P, y) <= i-c
        if kind == 'C':
            power = 2*i-2*p-t-x
            assert power == y-k and 8*power > L and power <= r <= 2*p
            assert (951*L > 100*(i-x) > 511*L)
        else:
            power = max(c+1, r-x)
            assert k-2*p == t+x+y-i and power <= y
            assert t+x-i+power >= 0
        assert i-power >= max(t, x)
        koszul(M, H, power, P, y)


def main():
    rng = Random(30731)
    sizes = [2**m+j for m in [36, 37, 39, 47, 63, 81] for j in range(952)]
    sizes += [rng.randrange(2**36, 2**110) for _ in range(8000)]
    for a in sizes:
        endpoints(a)
        for kind in ('small', 'A', 'B', 'C'):
            transfers(a, kind, rng)
    print('area, prefix, lifting and counting thresholds', len(sizes))
    print('small and large profile samples', 4*len(sizes))
    print('labelled transfer inequalities', 10*len(sizes))
    print('All integer checks passed.')


if __name__ == '__main__':
    main()
