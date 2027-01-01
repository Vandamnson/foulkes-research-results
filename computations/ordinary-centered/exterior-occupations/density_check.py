"""Exact local identities for Density.md and Mixed.md. Python 3 standard library.
These checks do not establish the asymptotic bounds.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from random import Random

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def sign(items):
    return (-1) ** sum(x > y for i, x in enumerate(items) for y in items[i+1:])


def determinant(mat):
    a = [list(map(F, row)) for row in mat]
    answer = F(1)
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return F(0)
        if i != j:
            a[i], a[j] = a[j], a[i]
            answer = -answer
        pivot = a[i][i]
        answer *= pivot
        for j in range(i+1, len(a)):
            q = a[j][i] / pivot
            for k in range(i+1, len(a)):
                a[j][k] -= q * a[i][k]
    return answer


def block(mat, rows, cols):
    return [[mat[i][j] for j in cols] for i in rows]


def minor(mat, rows, cols):
    return determinant(block(mat, rows, cols))


def transpose(mat):
    return [list(col) for col in zip(*mat)]


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in zip(*b)] for row in a]


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def inverse(a):
    n = len(a)
    det = determinant(a)
    return [[(-1)**(i+j) * minor(
        a, [k for k in range(n) if k != j],
        [k for k in range(n) if k != i]) / det for j in range(n)]
        for i in range(n)]


def reflection(n, seed):
    x = [1 + (i + 1)**2 + seed for i in range(n)]
    d = sum(t*t for t in x)
    return [[F(i == j) - F(2*x[i]*x[j], d)
             for j in range(n)] for i in range(n)]


def highest(mat, weight):
    return prod(minor(mat, range(i), range(i)) ** (w - z)
                for i, (w, z) in enumerate(zip(weight, weight[1:] + [0]), 1)
                if w != z)


def direct_sum(a, b):
    x, y = len(a), len(b)
    return [row+[F(0)]*y for row in a] + [[F(0)]*x+row for row in b]



def small_block_test():
    # Signed permutations are irreducible on each exterior power here.
    tested = 0
    for h, k in product((1, 2), (2, 3)):
        top = [4, 2][:h]
        n = h + k
        for seed in (0, 2):
            U = reflection(n, seed)
            assert mm(U, transpose(U)) == identity(n)
            A = block(U, range(h), range(h))
            C = block(U, range(h, n), range(h, n))
            reduced = mm(direct_sum(identity(h), inverse(C)), U)
            for r in range(1, k + 1):
                weight = top + [1]*r
                rows = list(range(h, h+r))
                samples = []
                for p in permutations(range(k)):
                    for signs in product((-1, 1), repeat=k):
                        g = [[F(signs[i]*(p[i] == j)) for j in range(k)]
                             for i in range(k)]
                        full = mm(direct_sum(identity(h), g), U)
                        coefficient = highest(full, weight)
                        assert coefficient == highest(A, top) * highest(
                            mm(g, transpose(inverse(C))), [1]*r)
                        samples.append((coefficient, full))
                for cols in combinations(range(n), r):
                    lhs = sum(c*minor(m, rows, cols) for c, m in samples) / len(samples)
                    rhs = highest(A, top)*minor(reduced, rows, cols) / comb(k, r)
                    assert lhs == rhs
                    tested += 1
    print("Small-block cancellation against exterior coefficients", tested)


def schur_wedge_test():
    rng = Random(62131)
    checks = inequalities = 0
    for h, k in [(1, 3), (2, 3), (3, 3), (4, 2)]:
        total = h+k
        for rep in range(5):
            if rep == 0:
                mat = reflection(total, 1)
            else:
                mat = [[F(rng.randrange(-4, 5), 7) for _ in range(total)]
                       for _ in range(total)]
            p = [F(i + 1, h+3) for i in range(h)]
            l = [row[:] for row in mat]
            for i in range(h):
                for j in range(total):
                    l[i][j] = (1-p[i])*(i == j) + p[i]*mat[i][j]
            a = block(l, range(h), range(h))
            b = block(l, range(h), range(h, total))
            c = block(l, range(h, total), range(h))
            d = block(l, range(h, total), range(h, total))
            correction = mm(c, mm(inverse(a), b))
            reduced = [[d[i][j]-correction[i][j] for j in range(k)] for i in range(k)]
            full = list(range(h))
            for r in range(k+1):
                tags = list(combinations(range(h, total), r))
                vec = [F(rng.randrange(-4, 5)) for _ in tags]
                sum_value = F(0)
                for i, left in enumerate(tags):
                    for j, right in enumerate(tags):
                        lhs = F(0)
                        for mask in product((0, 1), repeat=h):
                            weight = prod(x if bit else 1-x for x, bit in zip(p, mask))
                            main = [z for z in range(h) if mask[z]]
                            lhs += weight * minor(mat, main+list(left), main+list(right))
                        direct = minor(l, full+list(left), full+list(right))
                        rhs = determinant(a) * minor(
                            reduced, [z-h for z in left], [z-h for z in right])
                        assert lhs == direct == rhs
                        sum_value += vec[i]*vec[j]*lhs
                        checks += 1
                if rep == 0:
                    bound = prod(1-2*p[i]*(1-p[i])*(1-mat[i][i])
                                 for i in range(h))
                    assert sum_value**2 <= bound * sum(v*v for v in vec)**2
                    inequalities += 1
    print("Bernoulli wedge determinants and Schur complements", checks)
    print("Decomposable wedge norm bounds", inequalities)



def decrease(pattern, i):
    assert pattern[i] > 0
    return pattern[:i]+(pattern[i]-1,)+pattern[i+1:]


def antisymmetric_key(items):
    assert len(set(items)) == len(items)
    return tuple(sorted(items)), sign(items)


def harmonic_blocks_test():
    terms = contractions = 0
    for m in range(3, 7):
        ranks = Counter()
        for u in range(2):
            # A tag letter index u sits in a separate two-dimensional U.
            raw = [(12, 1+4*j, 1+4*(m-j))+(1,)*(m-3)
                   for j in range(m+1)]
            r = sum(raw[0])-1
            wedge = Counter()
            for special in range(m+1):
                for perm in permutations(range(m)):
                    coefficient = (-1)**special * sign(perm)
                    pos = 0
                    factors = []
                    for j, initial in enumerate(raw):
                        if j == special:
                            factors.append((u, initial))
                        else:
                            c = perm[pos]
                            coefficient *= initial[c]
                            factors.append((-1, decrease(initial, c)))
                            pos += 1
                    key, parity = antisymmetric_key(factors)
                    assert not wedge[key]
                    wedge[key] = coefficient * parity
                    assert all(sum(v)-(letter >= 0) == r and v[0] in (11, 12)
                               for letter, v in key)
                    expected = tuple(sum(v[i] for v in raw)-1 for i in range(m))
                    assert tuple(sum(v[i] for _, v in key) for i in range(m)) == expected
                    assert not ranks[key]
                    ranks[key] = 1
            assert len(wedge) == factorial(m+1)
            terms += len(wedge)
            for letter, i in product(range(2), range(m)):
                out = Counter()
                for word, coeff in wedge.items():
                    for j, (jletter, v) in enumerate(word):
                        if jletter == letter:
                            key, parity = antisymmetric_key(
                                word[:j]+((-1, decrease(v, i)),)+word[j+1:])
                            out[key] += parity*coeff*v[i]
                            contractions += 1
                assert not any(out.values())
    print("Distinct alternating cofactor tag terms", terms)
    print("Harmonic contraction summands cancelling exactly", contractions)


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for i in range(total+1):
        for rest in compositions(total-i, length-1):
            yield (i,)+rest


def subpatterns(word):
    for removed in product(*(range(x+1) for x in word)):
        remaining = tuple(x-r for x, r in zip(word, removed))
        ways = prod(comb(x, r) for x, r in zip(word, removed))
        yield remaining, ways


def thinning_test():
    rows = columns = transitions = 0
    delta = F(2, 7)
    for p, h, d in product(range(1, 4), range(1, 4), range(1, 4)):
        for k in range(5):
            column_totals = Counter()
            for u, x in product(compositions(k, p), compositions(k+d, h)):
                row_total = F(0)
                moments = [F(0)]*(p+h)
                for uu, uw in subpatterns(u):
                    j = k-sum(uu)
                    for xx, xw in subpatterns(x):
                        if sum(xx) != k+d-j:
                            continue
                        mass = (delta**j * (1-delta)**(k-j) *
                                F(uw*xw, comb(k+d, j)))
                        column_totals[uu, xx] += mass
                        row_total += mass
                        for i, z in enumerate(uu+xx):
                            moments[i] += mass*z
                        transitions += 1
                assert row_total == 1
                assert moments[:p] == [(1-delta)*z for z in u]
                assert moments[p:] == [(1-delta*k/(d+k))*z for z in x]
                rows += 1
            for (uu, xx), c in column_totals.items():
                s = sum(uu)
                j = k-s
                assert sum(xx) == d+s
                expected = ((1-delta)**s * delta**j * comb(s+p+j-1, j) *
                            F(comb(s+d+h+j-1, j), comb(s+d+j, j)))
                assert c == expected <= (1-delta)**s * delta**j * comb(s+p*h+j-1, j)
                columns += 1
    print("Paired thinning transitions", transitions)
    print("Stochastic rows and first moments", rows)
    print("Incoming masses and coefficient majorants", columns)



def substitutions(word, mat):
    out = Counter({(0,)*len(word): F(1)})
    for index, count in enumerate(word):
        for _ in range(count):
            new = Counter()
            for pattern, coeff in out.items():
                for j, row in enumerate(mat):
                    if row[index]:
                        term = pattern[:j]+(pattern[j]+1,)+pattern[j+1:]
                        new[term] += row[index]*coeff
            out = new
    return out


def add_one(word, i):
    return word[:i]+(word[i]+1,)+word[i+1:]


def representation_test():
    created = moved = 0
    # Use ordinary monomials before factorial normalization. The ratio of
    # their squared norms checks the normalized spanning coefficients.
    for n in range(2, 5):
        mat = reflection(n, 3)
        inv = transpose(mat)
        for d in (1, 2, 3):
            basis = list(compositions(d, n))
            images = {x: substitutions(x, mat) for x in basis}
            images2 = {x: substitutions(x, mat) for x in compositions(d+1, n)}
            for word in basis:
                norm = prod(factorial(x) for x in word)
                for i in range(n):
                    # Conjugate multiplication by the i-th letter.
                    calculated = Counter()
                    for x, a in substitutions(word, inv).items():
                        for y, b in images2[add_one(x, i)].items():
                            calculated[y] += a*b
                    expected = Counter({add_one(word, j): mat[j][i] for j in range(n)})
                    assert all(calculated[y] == expected[y] for y in set(calculated)|set(expected))
                    enlarged = prod(factorial(x) for x in add_one(word, i))
                    assert enlarged == norm*(word[i]+1)
                    created += 1
                    # Conjugate the elementary first-column root E_{i1}.
                    calculated = Counter()
                    for x, a in substitutions(word, inv).items():
                        if x[0]:
                            for y, b in images[add_one(decrease(x, 0), i)].items():
                                calculated[y] += a*b*x[0]
                    expected = Counter()
                    for j, k in product(range(n), repeat=2):
                        if word[k]:
                            y = add_one(decrease(word, k), j)
                            expected[y] += mat[j][i]*inv[0][k]*word[k]
                            if k != j:
                                target = prod(factorial(x) for x in y)
                                assert target * word[k] == norm*(word[j]+1)
                    assert all(calculated[y] == expected[y] for y in set(calculated)|set(expected))
                    moved += 1
    print("Creation covariance identities", created)
    print("Conjugated matrix-unit actions", moved)


if __name__ == "__main__":
    small_block_test()
    schur_wedge_test()
    harmonic_blocks_test()
    thinning_test()
    representation_test()
