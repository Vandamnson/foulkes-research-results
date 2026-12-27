"""Independent small checks of the certificate in the last section."""
from itertools import permutations, product
from math import factorial
from examples import coefficient

assert __debug__


def verify_grid():
    # The example at a=9, M=1. Coefficients by a product of roots of unity.
    # X_i,Y_i include the signed maximal minor (overall sign normalized).
    P = 10009
    root = next(z for z in range(2, P) if pow(z, 12, P) == 1
                and pow(z, 6, P) != 1 and pow(z, 4, P) != 1)
    four = [pow(root, 3*i, P) for i in range(4)]
    three = [pow(root, 4*i, P) for i in range(3)]
    acc = count = 0
    for ex in product(four, *([three]*7)):
        x = ex+(0,)
        A, B = sum(x[:4]), sum(x[4:])
        X = [t*(B if i < 4 else -A) % P for i, t in enumerate(x)]
        Y = [0]*4+[-A]*4+[4*A]
        square = [v*v % P for v in X]
        val = 0
        for i, j in permutations(range(9), 2):
            b = [t for k, t in enumerate(square) if k != i and k != j]
            # Sum over ordered choices of the two other slots.
            more = sum(b)**2-sum(t*t for t in b)
            val += square[i]*X[j]*(X[j]*Y[i]-X[i]*Y[j])*more
        acc = (acc+val*prod(ex)) % P
        count += 1
    ans = acc*pow(count, -1, P) % P
    assert ans == coefficient(9, 1) % P
    print("a=9 M=1 grid pts =", count, "coefficient mod", P, "=", ans)


def prod(values):
    out = 1
    for x in values:
        out *= x
    return out


def explicit(a, m):
    # Enumerate injections, expand each bracket before discarding terms.
    p, n = 2*m-1, a//2
    v = (a-5*p)//2
    b = a-m
    target = (3,)+(2,)*(b-1)
    # Positions with zero x_i cannot occur in any term.
    total = 0
    visited = 0
    for idx in permutations(range(b), 2*p+v):
        visited += 1
        base = [0]*b
        for i in idx[2*p:]:
            base[i] += 2
        for sign_choices in product([0, 1], repeat=p):
            part = base.copy()
            # y powers must be on the active part of B.
            sign = 1
            for l, flip in enumerate(sign_choices):
                i, j = idx[2*l:2*l+2]
                if (j if flip else i) < n:
                    break
                part[i] += 2+flip
                part[j] += 2-flip
                sign *= (-1)**(flip+3*int(i >= n)+2*int(j >= n))
            else:
                if not all(u <= w for u, w in zip(part, target)):
                    continue
                x = [w-u for u, w in zip(part, target)]
                v0 = factorial(sum(x[:n]))*factorial(sum(x[n:]))
                total += sign*(v0//prod(factorial(i) for i in x))
    assert total == coefficient(a, m)
    print("a =", a, "M =", m, "injections =", visited, "coefficient =", total)


if __name__ == "__main__":
    verify_grid()
    explicit(9, 1)
    explicit(11, 1)
    explicit(15, 2)
