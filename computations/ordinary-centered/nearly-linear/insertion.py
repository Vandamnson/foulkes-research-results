"""Rational checks of strip sums and weighted single-box insertions, Sections 3-5."""
from fractions import Fraction as F
from functools import cache
from math import prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "linear-area"))
from levels import parts, strips

assert __debug__


def lists(p, start=1):
    if not p:
        yield ()
        return
    for i in range(start, p+1):
        for n in range(1, p//i+1):
            for part in parts(n):
                for rest in lists(p-n*i, i+1):
                    yield ((i, part),)+rest


def corners(rho):
    for j, r in enumerate(rho):
        if j+1 == len(rho) or r > rho[j+1]:
            v = list(rho)
            v[j] -= 1
            yield tuple(filter(bool, v))


def run(a, b, q, s, p):
    delta = a-p
    x = s*q**a+(1-s)*q**b
    nstrips = ncorner = nlist = 0
    worst = F(0)

    @cache
    def weight(i, shape, r=0):
        u = int(i == 1)
        val = q**sum((j+u-r)*v for j, v in enumerate(shape))
        for j, v in enumerate(shape):
            for k in range(v):
                hook = v-k+sum(w > k for w in shape[j+1:])
                y = x*q**(1-i-u+k-j)
                assert 0 < y <= q**delta
                val *= (1-y*q**r)/(1-q**hook)
        return val

    @cache
    def add_strips(i, shape, r):
        assert i >= 2
        if not r:
            return weight(i, shape)
        return sum(q**(-r*(sum(shape)-sum(smaller)))*add_strips(i, smaller, r-1)
                   for smaller in strips(shape))

    @cache
    def paths(seq, k):
        if not k:
            return prod(weight(i, shape) for i, shape in seq)
        total = F(0)
        for j, (i, shape) in enumerate(seq):
            for eta in corners(shape):
                total += i*paths(seq[:j]+((i, eta),)+seq[j+1:], k-1)
        return total

    for i in range(1, p+1):
        for n in range(1, p//i+1):
            for shape in parts(n):
                value = weight(i, shape)
                ratio = sum(weight(i, v) for v in corners(shape))/value
                bound = n*(1-q)*q**(1-len(shape)-int(i == 1))/(1-q**delta)
                assert 0 < ratio <= bound
                worst = max(worst, ratio/bound)
                ncorner += 1
                if i >= 2:
                    for r in (1, 2, 3, 5):
                        val = add_strips(i, shape, r)
                        assert val == weight(i, shape, r)
                        bound = q**(-r*n)*((1-q**(delta+r))/(1-q**delta))**n
                        assert val <= bound*value
                        nstrips += 1
    for n in range(1, p+1):
        for seq in lists(n):
            height = max(len(shape) for i, shape in seq)
            bound = n*(1-q)*q**(-height)/(1-q**delta)
            for k in range(1, 1+min(3, sum(sum(sh) for i, sh in seq))):
                assert 0 < paths(seq, k) <= bound**k*paths(seq, 0)
                nlist += 1
    print("q", q, "mix", s, "a b p", a, b, p, "strip sums", nstrips,
          "corner sums", ncorner, "weighted path sums", nlist,
          "max ratio to (12)", round(float(worst), 6))


if __name__ == "__main__":
    for q, s in [(F(2, 3), F(0)), (F(7, 8), F(1, 3)), (F(11, 12), F(1))]:
        run(13, 17, q, s, 12)
