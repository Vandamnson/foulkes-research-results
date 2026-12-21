"""Exact checks of the block moment formulas and root counts, without sampling."""
from fractions import Fraction as F
from itertools import product
from math import factorial, prod
from cap import parts


def beta(a, b):
    return F(factorial(a-1)*factorial(b-1), factorial(a+b-1))


def det(matrix):
    A = [list(r) for r in matrix]
    val = F(1)
    for i in range(len(A)):
        assert A[i][i]
        val *= A[i][i]
        for j in range(i+1, len(A)):
            q = A[j][i]/A[i][i]
            for k in range(i+1, len(A)):
                A[j][k] -= q*A[i][k]
    return val


def integral(n, l, R, shift, other):
    # Expand the two Vandermondes for the beta weight into a moment determinant.
    return det([[beta(n-l+1+i+j-shift, R-n-l+1-other)
                 for i in range(l)] for j in range(l)])


moments = kinds = 0
for l, u, R in product(range(1, 6), range(1, 5), (48, 64, 129, 295)):
    for n in sorted({R//6, R//4, R//2, R-R//5}):
        if l+2*u >= min(n, R-n):
            continue
        mass = integral(n, l, R, 0, 0)
        ratios = []
        for v in (n, R-n):
            ratio = prod(F(R-i-z+1, v-i-z+1)
                         for i in range(1, l+1) for z in range(1, 2*u+1))
            ratios.append(ratio)
            assert integral(v, l, R, 2*u, 0) == ratio*mass
            moments += 1
        joint = integral(n, l, R, u, u)/mass
        assert joint**2 <= ratios[0]*ratios[1]
        kinds += 1


# Arc length 1/2 covers less than 1/12 of the unit circle. All unmarked
# trivial eigenvalues coincide. Remove precisely one, never one per cycle.
tested = special = 0
for m in range(3, 21):
    for c in parts(m, m, m):
        if c[0] == 1:
            continue
        lengths = sorted(set(c)-{0})
        k = m-c.count(1)
        for marking in product(*(range(1+c.count(h)) for h in lengths)):
            free = tuple(h for h, t in zip(lengths, marking)
                         for _ in range(c.count(h)-t))
            if not free:
                continue
            moved = tuple(h for h in c if h > 1)
            if k >= 4:
                outside = sum(h-h//12-1 for h in moved)-1
                assert 4*outside >= k
            elif free == (2,):
                assert k == 2
                special += 1
            else:
                # A moved marked cycle keeps all roots. A moved unmarked
                # one keeps a separated pair unless it is the lone swap.
                assert k == 3 or 2 not in free or 1 in free
            tested += 1
print("Single and joint inverse determinant moment checks:", moments, kinds)
print("Cycle types with distinct markings, exceptional configurations:", tested, special)
