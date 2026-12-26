"""A determinant tensor on four mixed quintics and its binary pencil over Q."""
from itertools import permutations
from math import comb
from fractions import Fraction as Q
from functools import lru_cache

# A form returns its evaluations on products of five letters.
basis = tuple(tuple(int(i == j) for i in range(5)) for j in range(5))
forms = (
    {(0, 0, 0, 0, 1): 1},
    {(1, 1, 1, 1, 2): 1},
    {(2, 2, 2, 2, 3): 1, (2, 2, 2, 2, 4): 1},
    {(0, 3, 3, 3, 3): 1, (0, 4, 4, 4, 4): 2})
assert all(len(set(key)) > 1 for f in forms for key in f)
pis = [(pi, (-1)**sum(x > y for i, x in enumerate(pi) for y in pi[i+1:]))
       for pi in permutations(range(4))]


def power():
    # Four slots of degree five. Expand det^5 combining identical products.
    coeff = {((),)*4: 1}
    for _ in range(5):
        out = {}
        for cols, c in coeff.items():
            for pi, sign in pis:
                new = tuple(tuple(sorted(s+(j,))) for s, j in zip(cols, pi))
                out[new] = out.get(new, 0)+sign*c
        coeff = {cols: c for cols, c in out.items() if c}
    return coeff


det = power()


def evaluate(frame, order):
    @lru_cache(None)
    def coord(i, w):
        vals = 0
        for key, c in forms[order[i]].items():
            for perm in set(permutations(key)):
                a = c
                for j, h in zip(w, perm):
                    a *= frame[j][h]
                    if not a:
                        break
                vals += a
        return vals
    total = 0
    for cols, c in det.items():
        for i, word in enumerate(cols):
            c *= coord(i, word)
            if not c:
                break
        total += c
    return total


def discrim(poly):
    # Resultant with the derivative, divided by the leading coefficient.
    a = poly[::-1]
    b = [x*(5-i) for i, x in enumerate(a[:-1])]
    mat = [[Q(0)]*i+list(map(Q, row))+[Q(0)]*(9-i-len(row))
           for row in (a, b) for i in range(10-len(row))]
    out = Q(1, a[0])
    for j in range(9):
        k = next(k for k in range(j, 9) if mat[k][j])
        if k != j:
            mat[k], mat[j] = mat[j], mat[k]
            out = -out
        val = mat[j][j]
        out *= val
        for k in range(j+1, 9):
            mat[k] = [x-y*mat[k][j]/val for x, y in zip(mat[k], mat[j])]
    return out


def pencil():
    tests = 0
    for i, (x, y) in enumerate([(1, t) for t in range(-3, 4)]+[(0, 1), (2, 3)]):
        for sheared in (0, 1):
            # Simultaneous block shear, addition from F0, and determinant-two scaling.
            z = (sheared, -sheared, 0, x, y)
            cols = ((1+sheared, 0, 0, 0, 0), (sheared, 1, 0, 0, 0), basis[2], z)
            pi, sign = pis[(5*i+1)%24]
            val = evaluate(cols, pi)
            assert val == -5*(x+y)*(x**4+2*y**4)*(1+sheared)**5*sign
            tests += 1
    D = discrim([-5, -5, 0, 0, -10, -10])
    assert D
    print("determinant terms", len(det), "frame tests", tests, "quintic discriminant", D)
    print("pencil l=5, invariant degree 8, GL5 weight", (40, 40, 40, 20, 20))


def orbit_check():
    smallest = 10**9
    cases = 0
    for m in range(4, 81):
        for p in range(max(5, m), 2*m+41):
            D = comb(p+m-1, m-1)
            short = (m//2)*comb(p//2+m//2-1, m//2-1)
            assert 3*short <= D and 2*short <= D-m
            smallest = min(smallest, D-m-2*short)
            cases += 1
    print("mixed orbit bounds", cases, "minimum excess", smallest)


if __name__ == "__main__":
    pencil()
    orbit_check()
