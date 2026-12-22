"""Direct alternants versus skew determinants and the limiting signed product."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod
assert __debug__


def transpose(p):
    return tuple(sum(x > i for x in p) for i in range(max(p, default=0)))


def sign(p):
    return (-1)**sum(x > y for i, y in enumerate(p) for x in p[:i])


def rectangle(r, s):
    if not r:
        yield ()
        return
    for j in range(s+1):
        for rest in rectangle(r-1, j):
            yield (j,)+rest if j else ()


def complete(n, q, t):
    values = [q**0]
    for i in range(1, n+1):
        values.append(values[-1]/(1-q**i))
    for _ in range(2):
        for j in range(1, n+1):
            values[j] -= t*values[j-1]
    return values


def skew(p, pi, h):
    r = len(p)
    if any(a > b for a, b in zip(pi, p)):
        return 0
    v = pi+(0,)*(r-len(pi))
    return sum(sign(s)*prod(h[k] if k >= 0 else 0 for k in
               (p[i]-i+j-v[j] for i, j in enumerate(s))) for s in permutations(range(r)))


def signed(p, r, q, t):
    left = complete(max(p)+len(p), q, t)
    right = complete(max(r)+len(r), q, t)
    den = prod(skew(a, (), complete(max(a)+len(a), q, 0)) for a in (p, r))
    return sum((-t*t)**sum(pi)*skew(p, pi, left)*skew(r, transpose(pi), right)
               for pi in rectangle(len(p), len(r)))/den


def direct(p, r, q, t):
    # Expand the factors (1-t^2*x_i*y_j) one by one before alternating.
    h = complete(max(p+r)+max(len(p), len(r)), q, t)
    h0 = complete(len(h)-1, q, 0)
    def value(v, d, coeff):
        return sum(sign(s)*prod(coeff[x] if x >= 0 else 0 for x in
                   (v[i]-i+j-d[i] for i, j in enumerate(s))) for s in permutations(range(len(v))))
    num = 0
    for bits in product(range(2), repeat=len(p)*len(r)):
        row = [sum(bits[i*len(r):(i+1)*len(r)]) for i in range(len(p))]
        col = [sum(bits[j::len(r)]) for j in range(len(r))]
        num += (-t*t)**sum(bits)*value(p, row, h)*value(r, col, h)
    return num/prod(value(v, [0]*len(v), h0) for v in (p, r))


def prediction(p, r, q, t):
    def lists(w):
        v = transpose(w)
        I = [i for i, x in enumerate(w) if x > i]
        return [1-q**(w[i]-i) for i in I], [q**(i+1-v[i])-1 for i in I]
    a, b = lists(p)
    c, d = lists(r)
    return ((prod(1-y*t for y in b+d)/prod(1+x*t for x in a+c))**2
            *prod(1-t*t*x*y for x in a for y in c)*prod(1-t*t*x*y for x in b for y in d)
            /prod(1+t*t*x*y for x in a for y in d)/prod(1+t*t*x*y for x in b for y in c))


def sample(n, t, prec):
    with localcontext() as ctx:
        ctx.prec = prec
        p = (n*6, n*6, n//2)
        r = (n*7, n//3, n//3)
        q = D(n)/(n+1)
        return [format(f(p, r, q, D(t)), ".14f") for f in (signed, prediction)]


if __name__ == "__main__":
    count = 0
    shapes = [(1,), (3,), (2, 1), (3, 3), (3, 2, 1)]
    for p, r, q, t in product(shapes, shapes, (Q(3, 5), Q(6, 7)), (Q(1, 3), Q(7, 8))):
        assert direct(p, r, q, t) == signed(p, r, q, t)
        count += 1
    print("rational comparisons", count, flush=True)
    for t, n in product(["0.35", "0.8", "0.96"], [24, 96, 384, 1536]):
        values = sample(n, t, 70)
        assert values == sample(n, t, 115)
        print("t", t, "n", n, "signed and formula", *values, flush=True)
