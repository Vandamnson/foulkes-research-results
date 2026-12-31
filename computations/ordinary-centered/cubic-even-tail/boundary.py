"""Exact checks for Boundary.md. Python 3.10 or later, standard library.

Words in sorted coordinate indices stand for commutative monomials.
Axis 0 in this script is the first axis. All polynomial comparisons are exact.
"""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, permutations
from math import comb, factorial


def nonzero(c):
    return {key: value for key, value in c.items() if value}


def sign(row):
    return (-1)**sum(x > y for i, x in enumerate(row) for y in row[i+1:])


@cache
def signed_rows(n):
    return [(p, sign(p)) for p in permutations(range(n))]


def monomial(seq):
    return tuple(sorted(seq))


def pencil_index(i, j):
    """Entry i,j of Hess(F)/6 for F=s^3+3s sum(u_i^2).

    Return the index of the entry seen as a linear form. A missing index
    represents the zero entry. The same third-order tensor gives Hess(b)/2.
    """
    if i == j:
        return 0
    if i == 0 or j == 0:
        return i+j
    return None


@cache
def border(h, w, z):
    """Minus the bordered determinant with border vectors e_w and e_z.

    Use Laplace expansion in the given row order, without the adjugate
    formula or a change of coordinates. The last index denotes the border.
    """
    d = h+1

    @cache
    def det(cols):
        if not cols:
            return {(): 1}
        row = d+1-len(cols)
        result = Counter()
        for pos, col in enumerate(cols):
            if row == d or col == d:
                if (row, col) not in ((d, w), (z, d)):
                    continue
                factor = ()
            else:
                idx = pencil_index(row, col)
                if idx is None:
                    continue
                factor = (idx,)
            for word, coeff in det(cols[:pos]+cols[pos+1:]).items():
                result[monomial(word+factor)] += (-1)**pos * coeff
        return nonzero(result)

    return {word: -coeff for word, coeff in det(tuple(range(d+1))).items()}


def twice(poly, a, b):
    """Take two partial derivatives."""
    for word, coeff in poly.items():
        times = word.count(a) * (word.count(b)-int(a == b))
        if not times:
            continue
        left = list(word)
        left.remove(a)
        left.remove(b)
        yield tuple(left), times * coeff


@cache
def contractions(k, pair):
    """Enumerate the two permutations separately before collecting terms.

    For a pair there are w,z,x and k-2 ordinary cubics. For an appended
    height there are x and k ordinary cubics. Normalize each Hessian of F
    by 6 and each Hessian of b by 2. Only x derivatives remain to take.
    """
    terms = Counter()
    x = 2 if pair else 0
    for p, u in signed_rows(k+1):
        for q, v in signed_rows(k+1):
            entries = []
            for i in range(k+1):
                if i == x:
                    continue
                a = pencil_index(p[i], q[i])
                if a is None:
                    break
                entries.append(a)
            else:
                w, z = (entries[:2] if pair else (None, None))
                terms[w, z, p[x], q[x], monomial(entries[x:])] += u*v
    return nonzero(terms)


def pair_covariant(h, k):
    result = Counter()
    for (w, z, a, b, rest), weight in contractions(k, True).items():
        for word, coeff in twice(border(h, w, z), a, b):
            if not word or max(word) <= k:
                result[monomial(word+rest)] += weight * 4 * 6**(k-2) * coeff
    return nonzero(result)


def append_height(poly, ell):
    result = Counter()
    for (_, _, a, b, rest), weight in contractions(ell, False).items():
        for word, coeff in twice(poly, a, b):
            if not word or max(word) <= ell:
                result[monomial(word+rest)] += weight * 6**ell * coeff
    return nonzero(result)


def product(f, g):
    result = Counter()
    for u, a in f.items():
        for v, b in g.items():
            result[monomial(u+v)] += a*b
    return nonzero(result)


def binary_append(poly, q):
    """Evaluate the indicated binary expression at e_1 after contracting."""
    F = {(0,0,0): 1, (0,1,1): 3}
    B = {(0,0): 1, (1,1): -1}
    J = {(0,0,1): -6, (1,1,1): -2}
    if q == 1:
        order, target = 2, F
    else:
        order = q
        target = J if q % 2 else {(): 1}
        for _ in range((q-3*(q%2))//2):
            target = product(target, B)
    # Use both terms of each binary contraction on the two arguments.
    total = Counter({(x, y): v*w for x, v in poly.items()
                     for y, w in target.items()})
    for _ in range(order):
        new = Counter()
        for (x, y), value in total.items():
            for i in (0, 1):
                j = 1-i
                times = x.count(i) * y.count(j)
                if times:
                    a, b = list(x), list(y)
                    a.remove(i)
                    b.remove(j)
                    new[tuple(a), tuple(b)] += value * times * (-1)**i
        total = new
    return sum(v for (x, y), v in total.items() if not any(x+y))


def radial_checks():
    pairs = steps = binary = 0
    largest = 0
    for h in range(2, 8):
        for k in range(2, min(h, 5)+1):
            initial = pair_covariant(h, k)
            p0 = h+k-4
            c0 = 6**(k-2)*factorial(k-2)*comb(k, 2)*8*(h+1)*(h+2)
            assert initial == {(0,)*p0: c0}, (h, k, initial)
            pairs += 1
            if p0 < 2:
                continue
            for tail_len in range(3):
                for heights in combinations_with_replacement(range(2, k+1), tail_len):
                    poly, p, c = initial, p0, c0
                    for t in reversed(heights):
                        poly = append_height(poly, t)
                        c *= 6**t * factorial(t) * p * (p-1)
                        p += t-2
                        assert poly == {(0,)*p: c}
                        steps += 1
                    largest = max(largest, p)
                    for q in range(p+1):
                        value = binary_append(poly, q)
                        if q == 1:
                            expected = c * 6*p*(p-1)
                        else:
                            v = (-1)**(q//2) if q%2 == 0 else -2*(-1)**((q-3)//2)
                            expected = c*v*factorial(q)*factorial(p)//factorial(p-q)
                        assert value == expected != 0, (h, k, heights, q)
                        binary += 1
    print("Exact radial polynomials for", pairs, "starting pairs and", steps,
          "append operations.")
    print("Binary contractions:", binary, "through order", largest)


def direct_weights(d, limit):
    """Product of the geometric series for cubic monomials."""
    weights = {(0,)*d: 1}
    for triple in combinations_with_replacement(range(d), 3):
        result = Counter()
        for key, coeff in weights.items():
            nxt = list(key)
            for _ in range(limit-sum(key)//3+1):
                result[tuple(nxt)] += coeff
                for i in triple:
                    nxt[i] += 1
        weights = result
    return weights


def small_cases():
    for d in (3,4):
        table = direct_weights(d, 8)
        for lam in ((6,6,6), (6,6,4,2), (7,6,6,2), (8,8,6,2)):
            if len(lam) != d:
                continue
            subtotal = Counter()
            for p, parity in signed_rows(d):
                weight = tuple(lam[i]+p[i]-i for i in range(d))
                subtotal[parity] += table[weight]
            value = subtotal[1]-subtotal[-1]
            assert value == cubic(lam) > 0
            print(lam, "even", subtotal[1], "odd", subtotal[-1], "difference", value)


@cache
def shift(lam, amount):
    """Subtract a power sum on the Weyl alternant and restore order."""
    rank = len(lam)
    beta = [a+rank-1-i for i, a in enumerate(lam)]
    output = []
    for i, b in enumerate(beta):
        replacement = b-amount
        if replacement < 0 or replacement in beta:
            continue
        j = i
        while j+1 < rank and beta[j+1] > replacement:
            j += 1
        new = beta[:i]+beta[i+1:j+1]+[replacement]+beta[j+1:]
        label = tuple(x-rank+1+t for t, x in enumerate(new) if x > rank-1-t)
        output.append((label, (-1)**(j-i)))
    return tuple(output)


@cache
def cubic(lam):
    if not lam:
        return 1
    m, r = divmod(sum(lam), 3)
    assert not r
    if len(lam) > m:
        return 0
    total = 0
    for j in range(1, m+1):
        for sub, a in shift(lam, 3*j):
            total += 2*a*cubic(sub)
        for sub, a in shift(lam, j):
            for sub2, b in shift(sub, 2*j):
                total += 3*a*b*cubic(sub2)
            for sub2, b in shift(sub, j):
                for sub3, c in shift(sub2, j):
                    total += a*b*c*cubic(sub3)
    value, r = divmod(total, 6*m)
    assert r == 0 and value >= 0
    return value


def partitions(n, cap):
    if not n:
        yield ()
    for j in range(1, min(n, cap)+1):
        for tau in partitions(n-j, j):
            yield (j,)+tau


def boundary_checks(limit):
    count = zeros = 0
    for m in range(2, limit+1):
        checked = 0
        missing = []
        for tau in partitions(m, m//2):
            target = (m,)+tuple(2*a for a in tau)
            value = cubic(target)
            checked += 1
            if not value:
                missing.append(tau)
        expected = [(1,)*m]
        if m >= 4:
            expected.append((2,)+(1,)*(m-2))
        assert missing == expected, (m, missing)
        print("m", m, "labels", checked, "zeros", len(missing))
        count += checked
        zeros += len(missing)
    print("Total labels", count, "zeros", zeros)


def alternant_checks():
    for n in range(1, 6):
        lhs, delta = Counter(), Counter()
        for perm, s in signed_rows(n):
            term = {(): s}
            for i, k in enumerate(perm):
                j = k+1
                term = product(term, {(i,)*(n-j): 1, (i,)*(n+j): (-1)**k})
            lhs.update(term)
            delta[tuple(i for i, k in enumerate(perm) for _ in range(n-1-k))] += s
        rhs = delta
        for i in range(n):
            for j in range(i, n):
                rhs = product(rhs, {(): 1, (i, j): 1})
        assert nonzero(lhs) == nonzero(rhs)
    print("Alternant polynomials agree in ranks 1 through 5.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This check requires assertions.")
    small_cases()
    radial_checks()
    alternant_checks()
    boundary_checks(15)
    print("PASS")
