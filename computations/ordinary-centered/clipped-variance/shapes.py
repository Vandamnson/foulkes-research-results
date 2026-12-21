"""Rational checks on clipping, the rank comparison and the two example families."""
from fractions import Fraction as F
from itertools import combinations_with_replacement


def total(x):
    n = len(x)
    return sum(y*y for y in x)-F(sum(x)**2, n)+sum((n-1-2*i)*v for i, v in enumerate(x))


labels = 0
for a in range(2, 8):
    for b in range(a+1, a+4):
        for low in combinations_with_replacement(range(8), a):
            if sum(low) > a*b:
                continue
            lam = low[::-1]+(0,)*(b-a)
            clipping = F(2*b+1, 4)
            beta = tuple(min(x, clipping) for x in lam)
            c = beta[b//2]
            mass = sum(beta)
            assert total(beta) <= total(lam)
            assert total(beta)-total(beta[:a]) == (b-a)*mass*(1+F(mass, a*b))
            assert sum(abs(x-c) for x in beta)*b <= 2*total(beta)
            assert sum(min(x, b) for x in lam) >= mass
            labels += 1
print("Clipped lists including appended zeros:", labels)


def first_bounds(x):
    # When b=2**x and x is a multiple of 10 all initial row lengths are integral.
    b = 1 << x
    a = b-1
    # Use integer enclosures of log b via .69 < log 2 < .70.
    lo = 69*x//100
    hi = 70*x//100+1
    p_hi = hi//5
    t_lo, t_hi = lo**5, hi**5+1
    first = 1 << (19*x//10)
    constant = 1 << (14*x//10)
    assert t_hi < a//8
    assert first >> (p_hi-1) >= 1 << (17*x//10)
    assert constant > b*hi**40
    assert 2*first+t_hi*constant < a*b//2
    # The first t rows are clipped. Each contributes (b H^40 / 2)^2
    # to the centered square sum at least, even at maximal possible mean.
    ratio = t_lo*lo**80//(4*hi**84)
    assert ratio > 1
    assert (a*b)//(a//2-t_hi)+1 <= 4*b
    assert 4*b < constant
    # In the earlier range j <= p/2 the squared tail beyond the
    # geometric block and its linear sum are negligible in these samples.
    smallest = first >> (p_hi//2)
    assert 100*(t_hi*constant**2+17*b**3) < smallest**2
    print("Example log2(b)", x, "lower bound on v/H^84", ratio, "both completions passed")


for val in (10000, 20000, 100000):
    first_bounds(val)
