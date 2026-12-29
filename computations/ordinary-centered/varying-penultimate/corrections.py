"""Direct contractions for the small ranks, with exact mixed derivatives.

Each coefficient belongs to Q[s,t,u]/(s^2,t^2,u^2). A mask records
which variables occur. Bit 4 computes the derivative of U along U.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import factorial, prod


class Jets(dict):
    def __init__(self, terms=()):
        super().__init__({k: v for k, v in dict(terms).items() if v})

    def __add__(self, other):
        return Jets({i: self.get(i, 0) + other.get(i, 0)
                     for i in self.keys() | other.keys()})

    def __mul__(self, other):
        out = defaultdict(int)
        for k, v in self.items():
            for i, w in other.items():
                if not k & i:
                    out[k | i] += v*w
        return Jets(out)

    def scale(self, factor):
        return Jets({k: v*factor for k, v in self.items()})

    def deriv(self, bit):
        return Jets({k ^ bit: v for k, v in self.items() if k & bit})


one = Jets({0: 1})
zero = Jets()


def fac(m):
    return prod(factorial(v) for v in Counter(m).values())


def sign(seq):
    return (-1)**sum(x > y for i, x in enumerate(seq) for y in seq[i+1:])


def invariant(n):
    # The determinants are on all four slots in rank 4. In rank 3 the
    # successive determinants omit slots 0,1,2,3. Fix the first permutation
    # for rank 4, where permuting the slots preserves the product.
    rows = [tuple(k for k in range(4) if n == 4 or k != i)
            for i in range(4)]
    choices = [list(permutations(range(n))) for _ in rows]
    if n == 4:
        choices[0] = choices[0][:1]
    raw = Counter()
    for d in product(*choices):
        cols = [[] for _ in range(4)]
        for row, permutation in zip(rows, d):
            for j, i in zip(row, permutation):
                cols[j].append(i)
        key = tuple(sorted(tuple(sorted(c)) for c in cols))
        # Converting polynomial to tensor entries costs a common n! per slot.
        raw[key] += prod(map(sign, d))*prod(map(fac, key))
    scalar = raw[(tuple(range(n)),)*4]
    assert scalar
    return {m: F(c, scalar) for m, c in raw.items() if c}


def values(J, A):
    # Compute J and the normalized gradient in the monomial basis.
    value = zero
    dual = defaultdict(Jets)
    for m, c in J.items():
        missing = [k for k in m if k not in A]
        if len(missing) > 1:
            continue
        v = [A.get(k, zero) for k in m]
        if not missing:
            value += (v[0]*v[1]*v[2]*v[3]).scale(c)
        for i, k in enumerate(m):
            if not missing or k == missing[0]:
                d = prod(v[:i] + v[i+1:], start=one)
                dual[k] += d.scale(c/4)
    return value, {k: v for k, v in dual.items() if v}


def add(*args):
    out = defaultdict(Jets)
    for A in args:
        for m, c in A.items():
            out[m] += c
    return {m: c for m, c in out.items() if c}


def scale(A, v):
    return {m: c*v for m, c in A.items() if c*v}


def mul(A, B):
    result = defaultdict(Jets)
    for i, x in A.items():
        for j, y in B.items():
            result[tuple(sorted(i+j))] += x*y
    return add(result)


def derivative(A, m):
    # Ordinary partial derivative, divided by the multi-index factorial.
    out = {}
    for k, c in A.items():
        rest = list(k)
        coefficient = 1
        for i in m:
            if i not in rest:
                break
            coefficient *= rest.count(i)
            rest.remove(i)
        else:
            out[tuple(rest)] = c.scale(F(coefficient, fac(m)))
    return out


def hessian(A, n):
    entries = {(i, j): derivative(derivative(A, (i,)), (j,))
               for i in range(n) for j in range(n)}
    result = {}
    for p in permutations(range(n)):
        term = {(): one.scale(F(sign(p), (-1)**(n-1)*(n-1)))}
        for i, j in enumerate(p):
            term = mul(term, entries[i, j])
        result = add(result, term)
    return result


def U(J, A):
    _, dual = values(J, A)
    H = hessian(A, 4)
    return add(*(scale(derivative(H, m), c.scale(F(1, 16)))
                 for m, c in dual.items()))


def correct(n, J, A):
    j, _ = values(J, A)
    if n == 3:
        second = hessian(hessian(A, n), n)
        return add(scale(A, (j*j).scale(F(9, 8))),
                   scale(second, one.scale(F(-1, 8))))
    eps = Jets({4: 1})
    differential = U(J, add(A, scale(U(J, A), eps)))
    return add({k: v.deriv(4).scale(F(1, 12))
                for k, v in differential.items()},
               scale(A, (j*j*j).scale(F(5, 12))))


def proj(n, J, A):
    value, dual = values(J, A)
    quads = combinations_with_replacement(range(n), 2)
    result = {}
    for pair in quads:
        out = {pair: value}
        for seq in combinations_with_replacement(range(n), n-2):
            c = dual.get(tuple(sorted(seq+pair)))
            if c:
                out = add(out, scale(derivative(A, seq), c.scale(-1)))
        result[pair] = out
    return result


def check(n):
    J = invariant(n)
    root = tuple(range(n))
    A0 = {root: one}
    assert values(J, A0) == (one, A0)
    assert correct(n, J, A0) == A0
    P = proj(n, J, A0)
    for (i, j), img in P.items():
        assert img == ({(i, j): one} if i == j else {})
    print('rank', n, 'invariant monomials', len(J), 'clean projection verified')
    for i in root:
        A = add(A0, {(i,)*n: Jets({1: 1})})
        corrected = correct(n, J, A)
        assert proj(n, J, corrected) == P
        if n == 3:
            assert corrected == A0
        else:
            for j in root:
                if i == j:
                    continue
                w = {tuple(sorted((i, i, i, j))): Jets({1: 1})}
                assert correct(n, J, add(A0, w)) == A0
    print('rank', n, 'corrected first variations verified')
    if n == 4:
        count = raw = 0
        for i, j, k in product(root, repeat=3):
            if j == k:
                continue
            tangent = tuple(sorted(tuple(h for h in root if h != k)+(j,)))
            A = add(A0, {(i,)*4: Jets({1: 1})}, {tangent: Jets({2: 1})})
            for use_correction in (False, True):
                Q = proj(n, J, correct(n, J, A) if use_correction else A)
                vanishes = all(3 not in v for row in Q.values() for v in row.values())
                if use_correction:
                    assert vanishes
                else:
                    raw += int(not vanishes)
            count += 1
        assert raw > 0
        print('rank 4 mixed variations', count, 'nonzero before correction', raw,
              'after correction 0')


if __name__ == '__main__':
    check(3)
    check(4)
