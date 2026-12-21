"""Balanced traces and the marked degree cap, with fixed-site restrictions."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product, permutations
from math import prod
from collections import Counter


def parts(v, m, cap):
    if m == 0:
        if not v:
            yield ()
        return
    for i in range((v+m-1)//m, min(cap, v)+1):
        for x in parts(v-i, m-1, i):
            yield (i,)+x


@cache
def child(a):
    return tuple(product(*(range(y, x+1) for x, y in zip(a, a[1:]))))


@cache
def dim(a):
    f = prod((F(a[i]-a[j]+j-i, j-i)
              for i, j in combinations(range(len(a)), 2)), start=F(1))
    assert f.denominator == 1
    return int(f)


@cache
def balanced(a, d):
    if len(a) == 1:
        return int(a == (d,))
    return sum(balanced(c, d) for c in child(a) if sum(c) == (len(a)-1)*d)


@cache
def signed(n):
    return [(v, (-1)**sum(x > y for i, x in enumerate(v) for y in v[i+1:]))
            for v in permutations(range(n))]


@cache
def weights(total, cycles, caps):
    # Coefficients of h_total on the cycles. Variable z_i stands for
    # the common phase raised to the length of the corresponding cycle.
    if not cycles:
        return ((),) if total == 0 else ()
    return tuple((u,)+x for u in range(min(total//cycles[0], caps[0])+1)
                 for x in weights(total-u*cycles[0], cycles[1:], caps[1:]))


@cache
def extract(rows, cycles, caps):
    # Coefficient of a product of complete homogeneous functions.
    if len(rows) == 1:
        return int(rows[0] == sum(l*w for l, w in zip(cycles, caps)))
    return sum(extract(rows[1:], cycles, tuple(v-u for v, u in zip(caps, x)))
               for x in weights(rows[0], cycles, caps))


@cache
def trace(a, d, cycles):
    # Jacobi-Trudi with coefficients extracted directly in the cycle variables.
    b = tuple(i for i in a if i)
    total = 0
    for perm, sign in signed(len(b)):
        degrees = sorted(b[i]-i+h for i, h in enumerate(perm))
        if degrees[0] >= 0:
            total += sign*extract(tuple(v for v in degrees if v), cycles,
                                  (d,)*len(cycles))
    return total


@cache
def coeff(v, free):
    # Complete series of the unmarked permutation alphabet.
    if not free:
        return int(v == 0)
    return sum(coeff(v-j, free[1:]) for j in range(0, v+1, free[0]))


@cache
def segment(deg, free, marked, d):
    # Complete series of H_free plus phased marked cycles. Each marked
    # degree can saturate at d+1 since only strict exceedance matters.
    if not marked:
        return (((), coeff(deg, free)-coeff(deg-1, free)),)
    ans = Counter()
    for i in range(deg//marked[0]+1):
        for t, val in segment(deg-i*marked[0], free, marked[1:], d):
            ans[(min(i, d+1),)+t] += val
    return tuple((t, v) for t, v in ans.items() if v)


@cache
def capped(rows, free, marked, d):
    if not rows:
        return {(0,)*len(marked): 1}
    ans = Counter()
    for t, v in segment(rows[0], free, marked, d):
        for u, f in capped(rows[1:], free, marked, d).items():
            ans[tuple(min(d+1, x+y) for x, y in zip(t, u))] += f*v
    return {t: v for t, v in ans.items() if v}


@cache
def term(tail, free, marked, d):
    if not free or sum(tail) < sum(marked)*(d+1):
        return 0
    total = 0
    t = tuple(i for i in tail if i)
    for p, sign in signed(len(t)):
        rows = tuple(sorted(t[i]-i+k for i, k in enumerate(p)))
        if not rows or rows[0] >= 0:
            total += sign*capped(rows, free, marked, d).get((d+1,)*len(marked), 0)
    return total


@cache
def lifted(a, d, cycles, m):
    if len(a) == m:
        return F(trace(a, d, cycles), dim(a[1:]))
    L, tail = a[0], a[1:]
    assert cycles[-1] == 1
    val = F(0)
    for b in child(tail):
        l = (len(a)-1)*d-sum(b)
        if L >= l >= tail[0]:
            val += F(dim(b), dim(tail))*lifted((l,)+b, d, cycles[:-1], m)
    return val


if __name__ == "__main__":
    labels = comparisons = terms = nonzero = paths = negative = scalar = 0
    for n, d in product(range(3, 7), range(1, 5)):
        if n*d > 18:
            continue
        types = [tuple(i for i in c if i) for c in parts(n, n, n)]
        for a in parts(n*d, n, n*d):
            labels += 1
            for c in types:
                tr = trace(a, d, c)
                negative += tr < 0
                if c[0] == 1:
                    assert tr == balanced(a, d)
                comparisons += 1
                ans = 0
                for mask in product((0, 1), repeat=len(c)):
                    free = tuple(x for x, bit in zip(c, mask) if not bit)
                    marked = tuple(x for x, bit in zip(c, mask) if bit)
                    val = term(a[1:], free, marked, d)
                    terms += 1
                    nonzero += val != 0
                    if free == (2,) and set(marked) == {1}:
                        scalar += 1
                    ans += (-1)**len(marked)*val
                assert ans == tr
                for m in range(max(2, n-c.count(1)), n):
                    assert dim(a[1:])*lifted(a, d, c, m) == tr
                    paths += 1
    assert negative and nonzero and scalar
    print("Labels, cycle traces, negative traces:", labels, comparisons, negative)
    print("Marked terms, nonzero terms, exceptional spectra:", terms, nonzero, scalar)
    print("Ordinary-path identities for balanced traces:", paths)
