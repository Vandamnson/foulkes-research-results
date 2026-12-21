"""Check the level assignment by successive horizontal strips at rational radii."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from support import parts

assert __debug__


@cache
def strips(rho):
    low = rho[1:]+(0,)
    return [tuple(x for x in seq if x)
            for seq in product(*(range(y, x+1) for x, y in zip(rho, low)))]


def run(a, b, q, s, limit):
    x = (1-s)*q**b+s*q**a
    U, V = q**a, q**b
    L = [F(1)]
    for j in range(limit):
        L.append(L[-1]*(1-U/q**j)*(1-V/q**j)/((1-U*V/q**j)*(1-x/q**j)))
        assert 0 < L[-1] <= L[-2]
    tests = branches = 0
    for i in (1, 2, 3, 5):
        u = int(i == 1)

        @cache
        def hook(rho, l):
            out = q**((u-l)*sum(rho) + sum(k*v for k, v in enumerate(rho)))
            for j, v in enumerate(rho):
                for k in range(v):
                    h = v-k+sum(t > k for t in rho[j+1:])
                    c = k-j
                    r = x*q**(1-i-u+c)
                    assert 0 < r < F(1, 2)
                    out *= (1-q**l*r)/(1-q**h)
            return out

        @cache
        def pieri(rho, l):
            if l == 0:
                return hook(rho, 0)
            return sum(q**((u-l)*(sum(rho)-sum(alpha)))*pieri(alpha, l-1)
                       for alpha in strips(rho))

        for n in range(limit+1):
            for rho in parts(n):
                for l in (1, 2, 4, 6):
                    assert hook(rho, l) == pieri(rho, l)
                    assert 0 < hook(rho, l) <= q**(-2*l*n)*hook(rho, 0)
                    tests += 1
                    branches += len(strips(rho))
    print("q", q, "s", s, "shapes and levels", tests,
          "final strip summands", branches)


if __name__ == "__main__":
    for q, s in ((F(2, 3), F(0)), (F(7, 8), F(1, 3)), (F(15, 16), F(1))):
        run(32, 39, q, s, 9)
