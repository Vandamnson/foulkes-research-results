#!/usr/bin/env python3
"""Three-power amplitudes, the frozen extension, and the scales in the proof."""

from math import sqrt
from cmath import phase, exp

K = 10**6


def primary(r, T):
    gamma = 1-r/2-K*r*r/4
    s = (0j, complex(sqrt(1-K*r*r)), complex(sqrt(K)*r))
    peak = 0.
    count = 0
    for t in range(1, 2*T+4):
        a0, b0, c0 = s
        if t <= T:
            a = sqrt(r*t)/b0.conjugate()
            c2 = K*r*r+(abs(a)**2-r*t)/3
            b2 = 1-abs(a)**2-c2
            L = sqrt(b2)*abs(b0)
            R = sqrt(1+3/t)*sqrt(c2)*abs(c0)
            A = sqrt(1-1/t)*a*a0.conjugate()
            target = gamma-A
            rho = abs(target)
            assert L-R <= rho <= L+R
            # Stable triangle with the small side R kept explicitly.
            x = (rho*rho-L*L+R*R)/(2*rho)
            y = sqrt(R*R-x*x)
            z = complex(x, y)*exp(1j*phase(target))
            c = z/(sqrt(1+3/t)*c0.conjugate())
            b = (target-z)/b0.conjugate()
            s = a, b, c
        a, b, c = s
        if t <= T:
            assert abs(a*b0.conjugate()-sqrt(r*t)) < 1e-10
        else:
            assert abs(a*b0.conjugate()) < 2*sqrt(r*T)
        derivative = (sqrt(1-1/t)*a*a0.conjugate() +
                      b*b0.conjugate()+sqrt(1+3/t)*c*c0.conjugate())
        discarded = sum(abs(x)**2 for x in
            (sqrt(t-1)*a-sqrt(t)*derivative*a0,
             sqrt(t)*b-sqrt(t)*derivative*b0,
             sqrt(t+3)*c-sqrt(t)*derivative*c0))
        assert abs(abs(a)**2+abs(b)**2+abs(c)**2-1) < 1e-10
        if t <= T:
            peak = max(peak, abs(derivative-gamma))
            assert abs(derivative-gamma) < 1e-10
            assert abs(-abs(a)**2+3*abs(c)**2+r*t-3*K*r*r) < 1e-10
            assert discarded <= 4*K*r*r*(t+1)
        else:
            assert abs(derivative-1) < 2*r
            assert discarded <= 10/t
        count += 1
    return count


def margins():
    # Decimal exponents in ten-thousandths. These are finite bookkeeping.
    assert 2*(1700+5400-4400)+30 < 5580
    assert 2*(1700+5400)-4400 < 10980
    assert 10000+1700+5400-4400 < 15400
    assert 20000-2*(4500+10) <= 10980
    assert 10000-8800+4370 < 5580
    assert 10990 < 2*5500
    assert 15410-9970 < 5580
    assert 10000+5250 < 15400
    assert 2*(5250+90) < 10980
    assert 5250+90+30 < 5570
    assert 4700+6*30 < 5500
    assert 5000+30 < 5100 < 5150 < 5200 < 5250
    assert 230-2*6 > 40 and 3*40+3*6 < 230
    assert 230-6 > 220
    assert 5500-220 == 5280 and 10000+10-5280+40 < 5280


if __name__ == "__main__":
    sizes = [(1e-6, 900), (2e-6, 700), (1e-7, 5500), (2e-8, 12500)]
    print("three-power and frozen checks", sum(primary(r, t) for r, t in sizes))
    margins()
    print("exponent comparisons passed")
