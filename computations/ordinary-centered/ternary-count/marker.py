"""Compare the product with the power-sum expansion over the rationals."""
from fractions import Fraction as F
from pathlib import Path
import sys
from math import factorial
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-extras"))
from estimates import H, logs, series, schur, chi, parts
assert __debug__


def direct(m, c, x, u, z, y):
    # Product (8) specialized to two auxiliary variables. Keep the
    # logarithmic y derivative as a second component of the coefficient.
    val = {(i, j): (F(0), F(0)) for i in range(m+1) for j in range(m+1-i)}
    val[0, 0] = (F(1), F(0))
    order = sorted(val, key=sum)

    def factor(i, j, t, inverse=False):
        for a, b in order if inverse else reversed(order):
            if a < i or b < j:
                continue
            s, ds = val[a, b]
            v, dv = val[a-i, b-j]
            val[a, b] = s+t*v, ds+t*(dv+v*int(inverse))

    for i, j in ((1, 0), (0, 1)):
        for t in (1, x, u):
            factor(i, j, -1/(z*t))
        factor(i, j, -y/z**2, True)
    for d in range(1, m+1):
        for i in range(d+1):
            for a in range(c-d+1):
                for b in range(c-d-a+1):
                    q = x**a*u**b/z**d
                    if a+b < c-d:
                        factor(i, d-i, z*q)
                    factor(i, d-i, y*q, True)

    def extract(shape):
        a, b = (shape+(0,))[:2]
        p, q = val[a, b]
        h, k = val.get((a+1, b-1), (0, 0))
        return p-h, q-k
    return extract


def main():
    m = 5
    x, u = F(9, 10), F(7, 10)
    n = checked = 0
    print("cap z r shapes min b/m max b/m max normalized cap change")
    for c, z, r in [(9, F(3, 2), F(2, 3)), (13, F(2), F(5, 6)),
                    (18, F(1), F(1, 4)), (24, F(3), F(19, 20))]:
        old, new = [series(logs(m, cap, x, u, z, "actual")) for cap in (c, c+2)]
        prev = {}
        shifts, errors = [], []
        for y in (r, r/x):
            ref = direct(m, c, x, u, z, y)
            for d in range(1, m+1):
                for pi in parts(d):
                    coeff, extra = schur(old, pi), schur(new, pi)
                    v = sum(a*y**j for j,a in coeff.items())
                    deriv = sum(j*a*y**j for j,a in coeff.items())
                    vv = sum(a*y**j for j,a in extra.items())
                    if len(pi) <= 2:
                        assert (v, deriv) == ref(pi), (c, pi, v, deriv)
                        checked += 1
                    assert v > 0 and vv > 0 and deriv > 0
                    if y > r:
                        assert v > prev[pi]
                    prev[pi] = v
                    L = H(c-2, 1, x, u)+y/z*H(c-1, 1, x, u)
                    main = F(chi(pi, (1,)*d), factorial(d))*L**d
                    assert F(1, 20) < v/main < 20
                    shifts.append(deriv/(d*v))
                    errors.append(abs(vv/v-1)/(2*(1+1/(1-u))*x**c*d/H(c-2,1,x,u)))
                    n += 1
        print(c, z, r, len(shifts), *(f"{float(v):.6f}" for v in
                                      (min(shifts), max(shifts), max(errors))))
    print("value and log-derivative matches to direct products", checked)
    print("real sign, leading-scale and cap evaluations", n)


if __name__ == "__main__":
    main()
