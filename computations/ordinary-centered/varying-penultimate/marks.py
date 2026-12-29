"""Compare the two sides of the coefficient rule term by term.

Use a product of powers of separate linear forms at the old slots.
The direct side differentiates one factor per receiver in each output
minor that uses it. The other side expands marks via the ordinary
determinant formula. No sorting sign or falling factorial is shared.
"""
from collections import Counter
from itertools import permutations, product
from math import perm
from random import Random


def sign(word):
    return (-1)**sum(x > y for j, x in enumerate(word) for y in word[j+1:])


def determinant(columns):
    if len(set(columns)) < len(columns):
        return 0
    if not columns:
        return 1
    return sum((-1)**i * x[0] * determinant(tuple(y[1:] for j, y in enumerate(columns)
                                                if j != i))
               for i, x in enumerate(columns))


def multiply(A, B):
    out = Counter()
    for k, v in A.items():
        for l, w in B.items():
            if k & l == 0:
                out[k | l] += v*w
    return {k: v for k, v in out.items() if v}


def direct(a, g, R, D, linear, omissions):
    b, K = a+g, len(omissions)
    values = {0: 1}
    for omit in omissions:
        columns = tuple(i for i in range(b) if i not in omit)
        receivers = [i for i in columns if i in R]
        row = Counter()
        for which in product(D, repeat=len(receivers)):
            assignments = dict(zip(receivers, which))
            cols = tuple(linear[assignments.get(i, i)] for i in columns)
            coef = sign(omit + columns)*determinant(cols)
            if coef:
                mask = sum(1 << (a*R.index(j)+D.index(i))
                           for j, i in assignments.items())
                row[mask] += coef
        values = multiply(values, row)
    base = perm(b, g)**a
    for i in D:
        base *= perm(b-g, sum(i not in omit for omit in omissions))
    return {k: v*base for k, v in values.items()}


def marks(a, g, R, D, linear, omissions):
    b, K = a+g, len(omissions)
    values = {0: 1}
    for omit in omissions:
        row = Counter()
        # Receiver rows first and the old determinant row last.
        for p in permutations(omit):
            if p[-1] in R or any(i in R and R[j] != i for j, i in enumerate(p[:-1])):
                continue
            mask = sum(1 << (a*j+D.index(i)) for j, i in enumerate(p[:-1]) if i in D)
            minor = determinant(tuple(linear[i] for i in D if i != p[-1]))
            inverse = tuple(omit.index(x) for x in p)
            row[mask] += sign(inverse)*(-1)**D.index(p[-1])*minor
        values = multiply(values, row)
    e = {j: sum(j in o for o in omissions) for j in range(b)}
    orientation = sign(R+D)**K * (-1)**(g*K-sum(e[i] for i in R))
    for mask in values:
        values[mask] *= orientation
        for k, i in enumerate(D):
            n = sum((mask >> (a*j+k)) & 1 for j in range(g))
            d = e[i]-n
            values[mask] *= perm(b, K-d)*perm(b-K+d, g-n)
    return values


def check():
    rng = Random(7417)
    for a, g in [(3, 3), (4, 3), (5, 3), (4, 4)]:
        count = nonzero = terms = 0
        labels = tuple(range(a+g))
        for K in range(1, min(a, 3)+1):
            for _ in range(25):
                R = tuple(rng.sample(labels, g))
                D = tuple(i for i in labels if i not in R)
                linear = {i: tuple(rng.randint(-10, 10) for _ in range(a-1)) for i in D}
                omissions = [tuple(rng.sample(labels, g+1)) for _ in range(K)]
                args = a, g, R, D, linear, omissions
                lhs = direct(*args)
                rhs = marks(*args)
                assert lhs == rhs, (args, lhs, rhs)
                count += 1
                terms += len(rhs)
                nonzero += bool(rhs)
        assert nonzero >= 40
        print('a', a, 'g', g, 'tests', count, 'nonzero', nonzero,
              'nonzero mark coefficients', terms)


if __name__ == '__main__':
    check()
