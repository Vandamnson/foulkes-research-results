"""Check the suggested first differences using three reference widths."""
from math import comb, factorial
from functools import cache
from itertools import permutations, product
assert __debug__


# Adapted from fixed-columns/characters_fixed.py. Use the transposed series
# only. Exploit symmetry within each block and truncate after the last useful
# scalar level, including the shift of the excess letters by q. At most 2^d
# subset types contribute at each of f+1 scalar levels. The binomial bound
# allows repeats. The other factors bound the mixed numerator, the individual
# inverses, both alternants and the final scalar difference. Newton numerators
# are k times the nonnegative coefficients, k <= n. Thus keeping low digits
# before dividing by k is exact, even though individual terms can be signed.
def alternant(n):
    for p in permutations(range(n)):
        sign = (-1)**sum(y > x for i, x in enumerate(p) for y in p[:i])
        yield tuple(x-i for i, x in enumerate(p)), sign


def transpose(x):
    return tuple(sum(v >= i for v in x) for i in range(1, max(x, default=0)+1))


def series(n, f, c, r, s, upper):
    # u -> q*u makes all powers nonnegative. A deliberately generous base
    # allows both extraction and exact Newton division by the site count.
    d = r+s
    cap = n+d
    types = (1 << d)*(f+1)
    bound = (comb(types+n, n)*2**(r*s+1)*(cap+2)**(2*d)
             *factorial(r)*factorial(s))
    bits = (n*bound).bit_length()+3
    q = 1 << bits
    mask = (1 << (bits*(upper+1)))-1

    @cache
    def factors(h, i, j):
        length = f-c+1-i+j
        if length <= 0:
            return 0
        parity = c+i+j
        return (-1)**((h-1)*parity)*q**(i*h)*((q**(h*length)-1)//(q**h-1))

    def site(k, w):
        return ordered(k, tuple(sorted(w[:r])+sorted(w[r:])))

    @cache
    def ordered(k, w):
        if not k:
            return int(not any(w))
        out = 0
        for h in range(1, k+1):
            ranges = [range(min(1, x//h)+1) for x in w]
            for v in product(*ranges):
                out += (factors(h, sum(v[:r]), sum(v[r:]))
                        *site(k-h, tuple(x-h*y for x, y in zip(w, v))))
        result, rem = divmod(out & mask, k)
        assert rem == 0
        return result

    pairs = list(product(range(r), range(r, d)))

    @cache
    def with_cross(k, w):
        if not k:
            return site(n, w)
        out = with_cross(k-1, w)
        if k <= d:
            i = k-1
            for j in range(1, w[i]+1):
                coeff = (-1)**j*((q**(j+1)-1)//(q-1))
                out += coeff*with_cross(k-1, w[:i]+(w[i]-j,)+w[i+1:])
        else:
            i, j = pairs[k-d-1]
            if w[i] and w[j]:
                out -= q*with_cross(k-1, tuple(x-int(l in (i, j)) for l, x in enumerate(w)))
        return out

    @cache
    def polynomial(u, y):
        assert len(u) == r and len(y) == s
        out = 0
        for (a, sa), (b, sb) in product(alternant(r), alternant(s)):
            w = tuple(x+j for x, j in zip(u+y, a+b))
            if min(w, default=0) >= 0:
                assert max(w, default=0) <= cap
                out += sa*sb*with_cross(d+len(pairs), w)
        return (1-q)*out

    def value(u, y, B):
        shift = bits*(B-c+sum(u))
        assert B-c+sum(u) <= upper
        v = polynomial(u, y)
        x = ((v+((1 << (shift-1)) if shift else 0)) >> shift) % q
        return x-q if 2*x >= q else x

    return value


def N(p):
    return sum(i*v for i, v in enumerate(p))


def test(a, gap, c, nu):
    b, j, h = a+gap, c-1, transpose(nu)
    assert len(h) > c and len(nu) <= a-2
    def threshold(n):
        mu = h[j:]
        beta = tuple(n-2-x for x in h[:j][::-1])
        R = n-sum(mu)-sum(beta)
        return j+N(mu)+N(beta)+comb(max(R, 0), 2)+(beta[0] if j == 1 else 0)
    H = min(map(threshold, range(a+1, b+1)))
    assert H == threshold(a+1 if j == 1 else b)
    assert H >= nu[0]+1
    end = min(H+6, (a*b-sum(nu))//2)
    assert end > H
    def initial(n, maximum):
        beta = tuple(n-2-x for x in h[:j][::-1])
        mu = h[j:]
        R = n-sum(mu)-sum(beta)
        d = max(j, len(mu))
        F = a+b-n-j+1
        e = min(R-2*d-2, F-R-(beta[0] if j == 1 else 0))
        if e < 0:
            return []
        hooks = list(range(2, R+1))
        for shape in (mu, beta):
            for i, row in enumerate(shape):
                for col in range(row):
                    hooks.append(row-col+sum(x > col for x in shape[i+1:]))
        coeff = [1]+[0]*e
        for length in hooks:
            for idx in range(length, e+1):
                coeff[idx] += coeff[idx-length]
        assert min(coeff) > 0
        print("step", n, "finite formula at", threshold(n), "coefficients", coeff, flush=True)
        return ([0]*(threshold(n)-nu[0])+coeff)[:maximum]

    answers = []
    for n in range(a, b+1):
        f = a+b-n
        def ordinary(l):
            get = series(n, f, l, len(h)-l, l, end-l+sum(h[l:]))
            mu, beta = h[l:], tuple(n-2-v for v in h[:l][::-1])
            return [get(mu, beta, B) for B in range(nu[0], end+1)]
        values = ordinary(0)
        assert values == ordinary(j) == ordinary(c)
        assert min(values) >= 0
        if answers:
            diff = [new-old for new, old in zip(values, answers[-1])]
            assert min(diff) >= 0
            formula = initial(n, len(diff))
            assert diff[:len(formula)] == formula
            if threshold(n) <= end:
                assert diff.index(1) == threshold(n)-nu[0]
                assert not any(diff[:threshold(n)-nu[0]])
        answers.append(values)
    delta = [y-x for x, y in zip(answers[0], answers[-1])]
    start = H-nu[0]
    assert not any(delta[:start]) and delta[start] == 1 and min(delta[start:]) >= 1
    print("a b c", a, b, c, "nu", nu, "H", H, "checked from B", nu[0],
          "terminal S,T", (answers[0][-1], answers[-1][-1]),
          "gains from H", delta[start:], flush=True)


if __name__ == "__main__":
    for case in [(9, 1, 2, (4, 2, 2, 1, 1, 1, 1)), (10, 2, 2, (4, 2, 1, 1, 1, 1, 1)),
                 (11, 1, 2, (3, 3, 2, 1, 1, 1, 1, 1)), (11, 1, 4, (5, 4, 3, 3, 3, 3, 3, 3, 3)),
                 (14, 1, 2, (4, 2)+(1,)*10), (15, 2, 2, (3, 2)+(1,)*10)]:
        test(*case)
