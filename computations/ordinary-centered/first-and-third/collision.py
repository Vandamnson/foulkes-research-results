"""Check old and swapped arguments on alternating determinants of powers."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'fixed-order'))
from direct import det

assert __debug__


def coeff(vals, degree):
    # Newton interpolation at consecutive integers starting with 0.
    vals = list(vals)
    basis = [1]+[0]*degree
    result = Q(0)
    for j in range(len(vals)):
        result += Q(vals[0]*basis[degree], factorial(j))
        vals = [b-a for a, b in zip(vals, vals[1:])]
        basis = [v-j*w for v, w in zip([0]+basis, basis)]
    return result


def move(x, z, s):
    return [v+s*w for v, w in zip(x, z)]


def trial(a, rng):
    d = a-1
    def covector():
        return [rng.randrange(-2, 3) for _ in range(d)]
    funcs = [covector() for _ in range(a)]
    x = covector()
    z = [2*j for j in covector()]
    Y = [covector() for _ in range(d)]

    def dot(v, f):
        return sum(t*w for t, w in zip(v, f))

    def power(v):
        return [dot(v, f)**a for f in funcs]

    def deriv(v, w):
        return [a*dot(v, f)**(a-1)*dot(w, f) for f in funcs]

    def pair(x, z, e):
        assert all(w % 2 == 0 for w in z)
        return [j+e*(w//2) for j, w in zip(x, z)]

    # Use x +/- s z/2, including in the coefficient derivatives where
    # z varies by 2 t y_i in order to preserve integral arguments.
    nonzero = 0
    for i, y in enumerate(Y):
        others = [deriv(v, y) for j, v in enumerate(Y) if j != i]
        sign = (-1)**i
        old, swaps = [], []
        for s in range(2*a+1):
            p, m = pair(x, z, s), pair(x, z, -s)
            old.append(sign*det([deriv(p, y), deriv(m, y)]+others))
            rest = [power(p) if j == i else deriv(v, y) for j, v in enumerate(Y)]
            swaps.append(det([deriv(m, y)]+rest))

        def fi(xx, zz, k):
            return sign*coeff((det([power(pair(xx, zz, s)), power(pair(xx, zz, -s))]+others)
                               for s in range(2*a+1)), k)

        f1x = [fi(move(x, y, t), z, 1) for t in range(2*a)]
        f1z = [fi(x, move(z, y, 2*t), 1) for t in range(2)]
        f3z = [fi(x, move(z, y, 2*t), 3) for t in range(4)]
        predicted = [coeff(f1z, 1)/2, -coeff(f1x, 1)/2, coeff(f3z, 1)/2]
        assert [coeff(swaps, k) for k in range(3)] == predicted
        # Half the coefficient of t^2 includes the two factors from the second derivative.
        target = (coeff(f1x, 2)-coeff(f3z, 2))/2
        assert coeff(old, 1) == target
        nonzero += sum(x != 0 for x in predicted+[target])
    return nonzero


if __name__ == '__main__':
    rng = Random(33380)
    for a in [5, 6, 7]:
        nz = sum(trial(a, rng) for _ in range(2))
        assert nz
        print('a', a, 'coefficients', 8*(a-1), 'nonzero', nz)
