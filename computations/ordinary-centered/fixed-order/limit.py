"""Compare the limit formula with the leading coefficient of the exact operator.
Here a first moment is an independent variable, evaluated at the total at the end.
"""
from fractions import Fraction as Q
from math import factorial, prod
from random import Random

from direct import add, atom, compact, mul, null
from ranks import columns, probes

assert __debug__


def closed_form(rows, shift, t, col):
    n = len(rows)
    z = [sum(y[j]*h for y, _, h in rows) for j in range(len(rows[0][0]))]

    def expression(data, direction, drift):
        result = atom(1)
        for x, b, k in col:
            if len(x) == k == 1:
                v = add(atom(z[x[0]]), atom(direction[x[0]], order=1))
            else:
                terms = []
                for y, B, h in data:
                    terms.append(mul(atom(prod(y[l] for l in x)*prod(B[l] for l in b)),
                                     *([add(atom(h), atom(drift, order=1))]*k)))
                v = add(*terms)
            result = mul(result, v)
        return [result.get((0, i, 0), 0) for i in range(3)]

    base, slope, _ = expression(rows, [0]*len(z), 1)
    out = -2*shift**t*slope
    if t:
        out += 2*t*shift**(t-1)*base

    if not any(len(x) == k == 1 for x, _, k in col):
        return out
    # Interpolate at 0,1,2,3,... independently in each site
    # to get the squarefree part of the active-site substitution.
    from itertools import product
    nodes = list(range(1+max(1, sum(len(x) for x, _, _ in col))))
    derivative = []
    for j in nodes:
        # Derivative at zero of the j-th Lagrange polynomial.
        derivative.append(sum(Q(prod(-l for l in nodes if l not in (k, j)),
                                prod(j-l for l in nodes if l != j))
                              for k in nodes if k != j))
    for i, (x, _, l) in enumerate(rows):
        other = rows[:i]+rows[i+1:]
        if not any(x):
            continue
        for args in product(nodes, repeat=n-1):
            # Apply the functional with values 2*(-1)^k/(k+2)! on squarefree monomials.
            weights = [Q(1)]
            for u in args:
                weights = [(u == 0)*v+derivative[u]*w
                           for v, w in zip(weights+[0], [0]+weights)]
            coeff = sum(Q(2*(-1)**j, factorial(2+j))*w for j, w in enumerate(weights))
            if not coeff:
                continue
            vals = [([a+u*b for a, b in zip(y, x)], B, h)
                    for u, (y, B, h) in zip(args, other)]
            _, g, h = expression(vals, x, 0)
            out += shift**t*coeff*(g-(shift+l)*h)
    return out


def leading(rows, shift, t, col):
    extra = rows+[null(rows)]
    total = Q(0)
    for i, (_, _, h) in enumerate(extra):
        d = int(i == len(rows))
        for (mask, order, loss), v in compact(extra, shift, i, t, col).items():
            if not order or loss != d:
                continue
            k = mask.bit_count()
            total += v*Q(2*(-1)**k, factorial(k+2-loss))*(1 if order == 1 else -h-shift)
    return total


if __name__ == '__main__':
    rng = Random(719)
    for p in [0, 1]:
        n = 4+p
        for t in range(4):
            data = list(columns(3-t, p))
            nz = 0
            for col in data:
                rows, shift = probes(rng, n, 3-t, p)
                lhs = leading(rows, shift, t, col)
                rhs = closed_form(rows, shift, t, col)
                assert lhs == rhs, (p, t, col, rows, lhs, rhs)
                nz += bool(lhs)
            print('p', p, 't', t, 'limits checked', len(data), 'nonzero', nz)
