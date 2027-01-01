"""Exact checks of both moving-flag identities in Odd.md."""
from fractions import Fraction as Q
from itertools import permutations, combinations, product
from math import comb, factorial
from functools import lru_cache
from virtual import determinant


def sub(u, v):
    return tuple(x-y for x, y in zip(u, v))


def coeff_mul(u, v, max_deg):
    w = [0] * min(max_deg+1, len(u)+len(v)-1)
    for i, x in enumerate(u):
        for j in range(min(len(v), len(w)-i)):
            w[i+j] += x*v[j]
    return tuple(w)


def vandermonde(values, max_deg):
    result = (1,)
    for i, x in enumerate(values):
        for y in values[i+1:]:
            if x == y:
                return (0,)*(max_deg+1)
            result = coeff_mul(result, sub(x, y), max_deg)
    return result


def e2(values):
    ans = [0, 0, 0]
    for a, b in combinations(values, 2):
        ans = [x+y for x, y in zip(ans, coeff_mul(a, b, 2))]
    return tuple(ans)


def verify(h, q, gap, short):
    a, b, w = h+q, h+q+gap, q+gap
    m = comb(h-(2 if short else 1), 2)
    # z_i(t) is recorded as (constant coefficient, coefficient of t).
    small = [(0, (-2)**i) for i in range(1, h-1)]
    z = [(1, 0), (-1, -sum(x[1] for x in small))] + small
    x = z + [(0, 0), (0, 0)]
    coords = [tuple(b*int(i == j)-1 for j in range(h))
              for i in range(h+1)] + [(0,)*h]
    weights = [1]*h + [w, -gap]

    @lru_cache(None)
    def affine(labels):
        mat = [sub(coords[c], coords[labels[-1]]) for c in labels[:-1]]
        return determinant(mat)

    total = 0
    # Only the large determinant requires distinct classes on A,E. The last
    # position may independently lie in any class, including a repeated one.
    for slots in permutations(range(h+2), h+1):
        L = slots[:-1] if short else slots
        vals = tuple(x[i] for i in L)
        vand = vandermonde(vals, m)
        if not any(vand):
            continue
        remaining = weights[:]
        freq = 1
        for idx in slots:
            freq *= remaining[idx]
            remaining[idx] -= 1
        main = affine(slots)
        for T, count in enumerate(remaining):
            if not count:
                continue
            elem = e2([sub(v, x[T]) for v in vals])
            if short:
                elem = coeff_mul(elem, elem, m)
                det = main**(q-1) * affine(L + (T,))
            else:
                det = main**q
            head = coeff_mul(vand, elem, m)[m]
            total += freq * count * det * head
    total = Q(total, b**(q*h))
    if short:
        formula = (factorial(h)*a*Q(w,b)*(w-1-gap*Q(w**(q-1)-1,b**(q-1)))
                   *vandermonde(z,m)[m])
    else:
        formula = (-factorial(h+1)*(q-1)*(w-gap*Q(w,b)**q)
                   *vandermonde(z+[(0,0)],m)[m])
    assert total and total == formula, (h, q, gap, short, total, formula)
    return total


if __name__ == "__main__":
    n = 0
    for short in [False, True]:
        for h, q, gap in product(range(3 if short else 2, 6), [3, 7], [1, 5]):
            ans = verify(h, q, gap, short)
            if q == 3 and gap == 1:
                print("short" if short else "full", "H", h, "q", q,
                      "g", gap, "pairing", ans)
            n += 1
    print(n, "passed")
