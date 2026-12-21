"""Compute (2) by Schur functors, compare with monomial Weyl extraction."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "binary-asymptotics"))
from coefficients import weyl_table
from operators import chi, classes, parts

assert __debug__


def mul(a, b):
    c = defaultdict(Fraction)
    for u, x in a.items():
        for v, y in b.items():
            c[tuple(sorted(u+v, reverse=True))] += x*y
    return {u: x for u, x in c.items() if x}


@cache
def schur(rho, i):
    """Power-sum expansion of s_rho[h_i]."""
    out = defaultdict(Fraction)
    for sig, z in classes(sum(rho)):
        f = chi(rho, sig)
        if not f:
            continue
        part = {(): Fraction(f, z)}
        for k in sig:
            part = mul(part, {tuple(k*t for t in u): Fraction(1, d)
                              for u, d in classes(i)})
        for u, v in part.items():
            out[u] += v
    return {u: v for u, v in out.items() if v}


def lists(p, top):
    if not p:
        yield 0, 0, (), {(): 1}
        return
    for i in range(1, min(p, top)+1):
        for n in range(1, p//i+1):
            for m in range(n+1 if i > 1 else 1):
                for rho in parts(n-m):
                    u = mul(schur(rho, i), schur((m,) if m else (), i))
                    e = sum(j*v for j, v in enumerate(rho)) + (n if i == 1 else 0)
                    hooks = tuple(1+y-j-1+sum(z >= j+1 for z in rho[k+1:])
                                  for k, y in enumerate(rho) for j in range(y))
                    for a, b, h, w in lists(p-i*n, i-1):
                        yield e+a, m+b, hooks+h, mul(u, w)


def shape_data(p):
    data = defaultdict(lambda: defaultdict(int))
    for e, m, hooks, pol in lists(p, p):
        if not m:
            continue
        for nu in parts(p):
            value = sum(chi(nu, r)*v for r, v in pol.items())
            assert value >= 0 and value == int(value)
            if value:
                assert nu[0] >= 2
                data[nu][e-m, tuple(sorted(hooks))] += int(value)
    for nu in parts(p):
        assert bool(data[nu]) == (nu[0] >= 2)
        if nu[0] >= 2 and all(t % 2 == 0 for t in nu):
            assert min(data[nu]) == (-p//2, ())
            assert data[nu][-p//2, ()] == 1
    return data


@cache
def partitions(d, hooks, length):
    v = [1]+[0]*length
    for h in tuple(i for i in range(1, length+1) if i != d)+hooks:
        for k in range(h, length+1):
            v[k] += v[k-h]
    return v


def prediction(a, b, data, B, length):
    return sum(v*partitions(b-a, hooks, length)[B-a-1-e]
               for (e, hooks), v in data.items() if B >= a+1+e)


def run():
    data = {nu: v for p in range(2, 11)
            for nu, v in shape_data(p).items() if v}
    print("noncolumn shapes through size 10", len(data))
    for nu in [(2,), (3,), (3, 1, 1), (4, 4), (4, 3, 2, 1), (3,)*3, (2,)*3+(1,)*4]:
        m = min(x for x, _ in data[nu])
        v = sum(n for (x, _), n in data[nu].items() if x == m)
        print(nu, "B0-a", m+1, "difference there", v)
    tests = profiles = firsts = exact = zeros = exceptional = large = 0
    for a, b, limit in [(12, 13, 6), (16, 19, 7), (21, 22, 7),
                         (28, 29, 7), (32, 37, 8), (40, 41, 8)]:
        nu_list = [nu for nu in data if sum(nu) <= limit]
        for (nu, v), (mu, w) in zip(weyl_table(b, a, nu_list), weyl_table(a, b, nu_list)):
            assert nu == mu
            z = [x-y for x, y in zip(v, w)]
            p = sum(nu)
            profiles += 1
            vals = data[nu]
            B0 = a+1+min(e for e, _ in vals)
            for B in range(nu[0], (a*b-p)//2+1):
                g = z[limit+B]-z[limit+B-1]
                exc = nu == (2,) and b == a+1 and B == B0+1
                assert (g > 0) == (B >= B0 and not exc) and g >= 0, (a, b, nu, B, g)
                tests += 1
                zeros += g == 0
                exceptional += exc
                large += B >= 2*a+1-2*p
                if B == B0:
                    firsts += 1
                    assert g == sum(n for (e, _), n in vals.items() if a+1+e == B0)
                if p <= a//4 and B < 2*a+1-2*p:
                    assert g == prediction(a, b, vals, B, 2*a)
                    exact += 1
    print("profiles", profiles, "first differences", firsts)
    print("legal rows checked", tests, "zeros", zeros, "extra zeros", exceptional)
    print("beyond finite formula", large, "finite coefficient comparisons", exact)


if __name__ == "__main__":
    run()
