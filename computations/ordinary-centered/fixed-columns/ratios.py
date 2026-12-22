"""Exact coefficient of (34) in examples, compared to the real ratio (38)."""
from collections import Counter
from functools import cache
from itertools import permutations, product
from math import comb, exp, expm1, factorial, fsum, isqrt, log, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import decompose, orbits, partitions

assert __debug__


def gaussian(m, k, d):
    if min(m, k) < 0:
        return [0]*(d+1)
    m, k = max(m, k), min(m, k)
    v = [1]+[0]*d
    for i in range(1, k+1):
        for j in range(i, d+1):
            v[j] += v[j-i]
        for j in range(d, m+i-1, -1):
            v[j] -= v[j-m-i]
    return v


def permute(v):
    for p in permutations(range(len(v))):
        t = tuple(x-i+j for i, (x, j) in enumerate(zip(v, p)))
        if min(t, default=0) >= 0:
            s = (-1)**sum(y > x for i, x in enumerate(p) for y in p[:i])
            yield t, s


def exact(n, f, c, positive, deficit, B):
    """Even width. Expand all nonempty types before convolution with the empty rectangle."""
    assert c % 2 == 0 and B >= c
    u, y = len(positive), len(deficit)
    D = sum(positive)+sum(deficit)
    G = B-c+sum(positive)
    m = f-c+1
    types = comb(D+u+y, u+y)*(m+D)
    bound = (factorial(u)*factorial(y)*(1 << (1+2*(u+y)+u*y))
             *comb(types+D, D))
    bits = (bound.bit_length()+10)//8*8
    q = 1 << bits
    mask = (1 << ((G+1)*bits))-1

    @cache
    def nonempty(t, v):
        a, b = sum(v[:u]), sum(v[u:])
        F = m-a+b
        if F <= 0:
            return 0
        # Truncate the positive polynomial in q, then shift for u -> q*u.
        z = gaussian(F-1, t, min(G, (F-1)*t))
        raw = b"".join(i.to_bytes(bits//8, "little") for i in z)
        return (int.from_bytes(raw, "little") << (bits*a*t)) & mask

    @cache
    def letter_terms(w):
        zero = (0,)*len(w)
        data = {(zero, 0): 1}
        for v in product(*(range(i+1) for i in w)):
            if not any(v):
                continue
            new = data.copy()
            for (h, r), coeff in data.items():
                limit = min((i-j)//k for i, j, k in zip(w, h, v) if k)
                for t in range(1, min(n-r, limit)+1):
                    key = tuple(j+k*t for j, k in zip(h, v)), r+t
                    new[key] = (new.get(key, 0)+coeff*nonempty(t, v)) & mask
            data = new
        return tuple((r, x) for (v, r), x in data.items() if v == w)

    @cache
    def finite(k, w):
        if not k:
            return letter_terms(w)
        data = Counter(dict(finite(k-1, w)))
        if k <= u+y:
            i = k-1
            for j in range(1, min(w[i], 2)+1):
                v = w[:i]+(w[i]-j,)+w[i+1:]
                for r, x in finite(k-1, v):
                    data[r] += (0, -1-q, q)[j]*x
        else:
            i, j = divmod(k-u-y-1, y)
            j += u
            if w[i] and w[j]:
                v = tuple(z-int(h in (i, j)) for h, z in enumerate(w))
                for r, x in finite(k-1, v):
                    data[r] -= q*x
        return tuple((r, x & mask) for r, x in data.items())

    numer = Counter()
    for (p, i), (b, j) in product(permute(positive), permute(deficit)):
        for r, poly in finite(u+y+u*y, p+b):
            numer[r] += i*j*(1-q)*poly
    total = 0
    for r, poly in numer.items():
        # Center each signed digit into [0,q), using an offset in every place.
        half = q//2
        offset = ((1 << (bits*(G+1)))-1)//(q-1)*half
        raw = ((poly+offset) & mask).to_bytes((G+1)*(bits//8), "little")
        z = gaussian(m-1, n-r, G)
        for i in range(G+1):
            val = int.from_bytes(raw[i*(bits//8):(i+1)*(bits//8)], "little")-half
            total += val*z[G-i]
    for fn in (finite, letter_terms, nonempty):
        fn.cache_clear()
    return total


def hooks(t):
    return prod(x-j+sum(v >= j for v in t[i+1:])+1
                for i, x in enumerate(t) for j in range(1, x+1))


def estimate(a, b, c, pos, neg, B):
    other = (c,)*(b-a)+neg
    k = a-sum(pos)-sum(neg)
    j = b-sum(pos)-sum(other)
    def mean(t):
        def term(i):
            return i/expm1(t*i) if t*i < 700 else 0
        return fsum(term(i)-term(i+b-c) for i in range(1, k+1))
    lo, hi = 0, 1
    assert k*(b-c)/2 > B-c > mean(hi)
    for _ in range(80):
        t = (lo+hi)/2
        if mean(t) < B-c:
            hi = t
        else:
            lo = t
    t = (lo+hi)/2
    def logrect(x, y):
        return fsum(log(-expm1(-t*(x+i)))-log(-expm1(-t*i)) for i in range(1, y+1))
    def A(x):
        return expm1(-t*x)/expm1(-t)
    value = (exp(logrect(a-c, j)-logrect(b-c, k))*(A(a-c)/A(b-c))**sum(pos)
             *A(a-c+2)**sum(other)/A(b-c+2)**sum(neg)*hooks(neg)/hooks(other))
    return value


def controls():
    count = positive_count = 0
    for n, f in ((4, 5), (5, 4), (5, 5)):
        direct = decompose(list(partitions(n*f, n)), lambda w: orbits(w, f, f)[n])
        for shape, actual in direct.items():
            for c in (2, 4):
                if len(shape) < 2 or shape[1] < c:
                    continue
                nu = shape[2:]+(0,)*(n-len(shape))
                pos = tuple(x-c for x in nu if x > c)
                neg = tuple(c-x for x in nu[::-1] if x < c)
                if sum(pos)+sum(neg) <= 5:
                    assert exact(n, f, c, pos, neg, shape[1]) == actual
                    count += 1
                    positive_count += actual > 0
    print("small direct controls", count, "positive", positive_count)


if __name__ == "__main__":
    controls()
    for c, g, pos, neg in ((2, 1, (), ()), (4, 1, (), ()), (2, 1, (1,), (1,)), (2, 2, (), ())):
        print("width", c, "gap", g, "positive", pos, "deficit", neg)
        for a in (36, 81, 144, 256, 400):
            B = isqrt(a**3)//2
            b = a+g
            S = exact(a, b, c, pos, neg, B)
            T = exact(b, a, c, pos, (c,)*g+neg, B)
            assert T > S > 0
            fitted = estimate(a, b, c, pos, neg, B)
            print("a", a, "B", B, "T/S %.5f" % (T/S), "predicted %.5f" % fitted,
                  "actual/predicted %.6f" % ((T/S)/fitted))
