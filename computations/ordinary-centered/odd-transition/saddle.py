"""Numerical tilted count check with two level cutoffs, using no external packages."""
from math import comb, exp, expm1, fsum, log, log1p, pi, sqrt
assert __debug__


def letters(m, g, row, col, X, s, cutoff):
    # Yield level/M, cost, mean, variance, multiplicity. Cost is k-h.
    for level in range(cutoff*m+1):
        y = level/m
        if level:
            v = 1/expm1(X*y)
            yield y, 0, v, v*(1+v), g
        w = 1/(1+exp(X*y-s))
        yield y, -1, w, w*(1-w), 1
        for p in range(2, g+1):
            u = X*y+s*(p-1)
            if p%2:
                v = 1/expm1(u)
                var = v*(1+v)
            else:
                v = 1/(1+exp(u))
                var = v*(1-v)
            yield y, p-1, v, var, comb(g, p)
    for n, swap in [(row, False), (col, True)]:
        for level in range(n):
            y = (level+1)/m
            v = 1/expm1(X*y)
            yield y, 0, v, v*(1+v), 1
            # q^i + exp(-s) q^j. A column has i=level and j=0.
            u = level/m
            if swap:
                yield u, 0, 1, 0, 1
                u = -u
            w = 1/(1+exp(X*u+s))
            yield u, 1, w, w*(1-w), 1


def solve(m, g, R, row, col, cutoff):
    # Newton correction using the covariance of energy/M and k-h.
    X, s = 3.0, 1.0
    for _ in range(40):
        a, b, c, d, f, h = -m, R, 0., 0., 0., 0.
        for y, w, u, v, n in letters(m, g, row, col, X, s, cutoff):
            a += y*u*n
            b += w*u*n
            c += y*y*v*n
            d += y*w*v*n
            f += w*w*v*n
            if w == -1:
                h += u
        assert c*f-d*d > 0
        if max(abs(a), abs(b)) < 2.e-12*m:
            assert abs(h*X/m-log1p(exp(s))) <= X/m
            return X, s, f, h
        dx = (f*a-d*b)/(c*f-d*d)
        ds = (c*b-d*a)/(c*f-d*d)
        scale = min(1, 0.65*X/max(abs(dx), 1e-8), 0.65*s/max(abs(ds), 1e-8))
        X, s = X+scale*dx, s+scale*ds
    raise ArithmeticError("iteration")


def orders(m, X, s, cost, exterior):
    # Consecutive infinite alphabet order ratios, normalized after the tails.
    values = [1.]
    for j in range(80*m):
        ratio = exp(-s*cost-(j*X/m if exterior else 0))/(-expm1(-(j+1)*X/m))
        values.append(values[-1]*ratio)
        if values[-1] > 1e80:
            values = [a*1e-80 for a in values]
        if ratio < 0.97 and values[-1] < 1e-22*max(values):
            break
    else:
        raise ArithmeticError("order tail")
    mass = fsum(values)
    return {i*cost: v/mass for i, v in enumerate(values) if v/mass > 1e-20}


def convolve(a, b):
    out = {}
    for i, v in a.items():
        for j, u in b.items():
            out[i+j] = out.get(i+j, 0.)+v*u
    return {k: v for k, v in out.items() if v > 1e-20}


def run(m, g, R, row, col):
    X, s, f, h = solve(m, g, R, row, col, 14)
    alt = solve(m, g, R, row, col, 24)
    assert max(abs(b-a)/(1+abs(a)) for a, b in zip(alt, (X, s, f, h))) < 1e-10
    q = {R: 1.}
    for p in range(2, g+1):
        one = orders(m, X, s, p-1, p%2 == 0)
        for _ in range(comb(g, p)):
            q = convolve(q, one)
    for length, sign in [(row, 1), (col, -1)]:
        for i in range(length):
            u = 1/(1+exp(s+sign*i*X/m))
            q = convolve(q, {0: 1-u, 1: u})
    empty = orders(m, X, s, -1, True)
    assert abs(fsum(q.values())-1) < 1e-11
    assert abs(fsum(i*v for i, v in q.items())-h) < 1e-8
    var = fsum((i-h)**2*v for i, v in q.items())+fsum((i+h)**2*v for i, v in empty.items())
    assert abs(var-f) < 1e-7
    prob = fsum(q.get(-i, 0)*v for i, v in empty.items())
    assert 0 < prob < 1
    print(m, g, R, row, col, *(format(x, ".7f") for x in
          (X, s, h*X/m, prob, prob*sqrt(2*pi*f))), flush=True)


if __name__ == "__main__":
    print("M g R_Omega row col Mx s hbar/L P[h=k] P[h=k]*sqrt(2*pi*variance)")
    for n in (24, 96, 384):
        run(n, 3, -2*n, 0, 0)
        run(n, 3, 0, 2*n, 0)
        run(n, 4, -n//2, n//2, n)
        run(n, 3, 5*n//4, n//2, 0)
        run(n, 2, n//4, 0, 0)
        def slope(s):
            return -fsum(w*u*m for _, w, u, _, m in letters(n, 2, 0, 0, 3., s, 14))/n
        assert slope(-.02) < slope(0.) == 0. < slope(.02)
        print("two positions R=0, slopes at -.02, 0, .02",
              *(format(slope(s)+0., ".7f") for s in [-.02, 0., .02]))
