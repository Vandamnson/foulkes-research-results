"""Small exact character tests for skew deletion, column substitution and two strips."""

from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb


@cache
def partitions(total, largest=None):
    if not total:
        return ((),)
    cap = total if largest is None else min(total, largest)
    return tuple((i,) + tail for i in range(cap, 0, -1)
                 for tail in partitions(total - i, i))


def row(shape, i):
    return shape[i] if i < len(shape) else 0


def add_column(shape, height):
    return tuple(row(shape, i) + 1 for i in range(height)) + shape[height:]


def horizontal(big, small, size):
    return (sum(big) - sum(small) == size and len(big) <= len(small) + 1
            and all(row(big, i) >= x >= row(big, i + 1)
                    for i, x in enumerate(small)))


@cache
def extensions(shape, size):
    # The increment below the first row is bounded by the preceding gap.
    gaps = [x - row(shape, i+1) for i, x in enumerate(shape)]
    result = []
    for tail in product(*(range(min(size, g)+1) for g in gaps)):
        if sum(tail) > size:
            continue
        changes = (size - sum(tail),) + tail
        out = tuple(x + y for x, y in zip(shape + (0,), changes) if x + y)
        assert horizontal(out, shape, size)
        result.append(out)
    return tuple(result)


@cache
def skew(big, small):
    """Littlewood–Richardson coefficients by lattice-word tableau enumeration."""
    if len(big) < len(small) or any(x < y for x, y in zip(big, small)):
        return Counter()
    cells = [(i, j) for i, length in enumerate(big)
             for j in range(length-1, row(small, i)-1, -1)]
    content = [0] * len(big)
    entries = {}
    totals = Counter()

    def fill(pos):
        if pos == len(cells):
            totals[tuple(x for x in content if x)] += 1
            return
        i, j = cells[pos]
        lo = entries.get((i-1, j), -1) + 1
        hi = entries.get((i, j+1), i)
        for val in range(lo, hi + 1):
            if val and content[val] == content[val-1]:
                continue
            entries[(i, j)] = val
            content[val] += 1
            fill(pos+1)
            content[val] -= 1
            del entries[(i, j)]

    fill(0)
    return totals


def times_row(coeffs, size):
    out = Counter()
    for part, count in coeffs.items():
        for shape in extensions(part, size):
            out[shape] += count
    return out


def det(matrix):
    """Fraction-free determinant. Swap rows if a pivot is zero."""
    rows = [list(line) for line in matrix]
    n = len(rows)
    last = 1
    sign = 1
    for k in range(n-1):
        if not rows[k][k]:
            other = next((i for i in range(k+1, n) if rows[i][k]), None)
            if other is None:
                return 0
            rows[k], rows[other] = rows[other], rows[k]
            sign = -sign
        pivot = rows[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                numerator = rows[i][j]*pivot - rows[k][j]*rows[i][k]
                assert numerator % last == 0
                rows[i][j] = numerator // last
        last = pivot
    return rows[-1][-1] * sign if n else 1


@cache
def dimension(shape, rank):
    if len(shape) > rank:
        return 0
    num = den = 1
    for i, j in combinations(range(rank), 2):
        num *= row(shape, i)-row(shape, j)+j-i
        den *= j-i
    assert num % den == 0
    return num // den


@cache
def check_skew(big, small):
    # In a rank supporting every output, check against Jacobi–Trudi at ones.
    n = len(big)
    def h(d):
        return comb(n+d-1, d) if d >= 0 else 0
    matrix = [[h(big[i] - row(small, j) - i + j)
               for j in range(n)] for i in range(n)]
    counts = skew(big, small)
    assert sum(v * dimension(x, n) for x, v in counts.items()) == det(matrix)
    return counts


def test_skew():
    shapes = labels = strict = shifted = gains = 0
    for size in range(1, 12):
        for gamma in partitions(size):
            for j in range(2, len(gamma)):
                e = gamma[j]
                short = gamma[:j] + gamma[j+1:]
                for n in range(sum(gamma[:j-1])+1):
                    for rho in partitions(n):
                        if len(rho) >= j or not skew(gamma, rho):
                            continue
                        shapes += 1
                        left = check_skew(gamma, rho)
                        right = times_row(check_skew(short, rho), e)
                        assert not left - right
                        labels += len(right)
                        strict += len(right - left)
                        for k in range(max(1, len(rho)), j):
                            out = check_skew(add_column(short, j), add_column(rho, k))
                            for nu, mult in skew(short, rho).items():
                                after = out[add_column(nu, j-k)]
                                assert after >= mult
                                shifted += 1
                                gains += after > mult
    print('Jacobi-Trudi checks', check_skew.cache_info().currsize)
    print('skew diagrams', shapes, 'coefficients', labels, 'strict', strict)
    print('shifted LR coefficients', shifted, 'strict', gains)


def lists(total, length):
    if length == 1:
        yield (total,)
    else:
        for x in range(total+1):
            for rest in lists(total-x, length-1):
                yield (x,) + rest


@cache
def grouped(degree, count, odd):
    """Symmetric or exterior powers by monomial counts and the Weyl alternant."""
    if not count:
        return Counter({(): 1})
    monomials = list(lists(degree, count))
    take = combinations if odd else combinations_with_replacement
    weights = Counter(tuple(map(sum, zip(*terms))) for terms in take(monomials, count))
    assert sum(weights.values()) == comb(len(monomials) + (0 if odd else count-1), count)
    out = Counter()
    for shape in partitions(degree * count):
        if len(shape) > count:
            continue
        for perm in permutations(range(count)):
            inv = sum(y > x for i, x in enumerate(perm) for y in perm[:i])
            exponent = tuple(row(shape, i) + perm[i] - i for i in range(count))
            out[shape] += (-1)**inv * weights[exponent]
        assert out[shape] >= 0
    rank = count + 1
    basis = comb(rank+degree-1, degree)
    assert sum(dimension(x, rank)*v for x, v in out.items()) == comb(
        basis + (0 if odd else count-1), count)
    return +out


@cache
def schur_times(first, second):
    if not second:
        return Counter({first: 1})
    if len(second) == 1:
        return Counter(extensions(first, second[0]))
    return +Counter({out: skew(out, first)[second]
                     for out in partitions(sum(first) + sum(second))})


def multiply(xs, ys):
    result = Counter()
    for x, a in xs.items():
        for y, b in ys.items():
            for z, c in schur_times(x, y).items():
                result[z] += a*b*c
    return result


@cache
def external(profile, moved, odd):
    # A representative for every orbit of increments. Untouched slots keep
    # their character; the increased external slots are counted separately.
    groups = [list(combinations_with_replacement(range(moved+1), n))
              for _, n in profile]
    out = Counter()
    for increases in product(*groups):
        if sum(map(sum, increases)) != moved:
            continue
        term = Counter({(): 1})
        for (degree, _), change in zip(profile, increases):
            term = multiply(term, grouped(degree, change.count(0), odd))
            for x in change:
                if x:
                    term = times_row(term, degree + x)
        out.update(term)
    return out


def test_substitution():
    profiles = ((), ((1, 1),), ((1, 2),), ((1, 3),), ((2, 2),), ((2, 3),),
                ((3, 2),), ((1, 1), (2, 2)), ((1, 2), (2, 2)))
    for odd in (False, True):
        trials = positive = strict = boundary = 0
        for size in range(1, 7):
            for core in partitions(size):
                k = len(core)
                if k > 3:
                    continue
                for profile in profiles:
                    b = k + 1 + sum(n for _, n in profile)
                    for z in (1, 2, 3):
                        if sum(d*n for d, n in profile) + size + z > 13:
                            continue
                        lhs = times_row(multiply(Counter({core: 1}),
                                                external(profile, 0, odd)), z)
                        rhs = Counter()
                        for r in range(z+1):
                            extra = external(profile, z-r, odd)
                            for tau in extensions(core, r):
                                if len(tau) <= k:
                                    rhs.update(multiply(Counter({tau: 1}), extra))
                        trials += 1
                        for shape, value in lhs.items():
                            if len(shape) < b:
                                assert value <= rhs[shape]
                                positive += 1
                                strict += value < rhs[shape]
                            else:
                                assert len(shape) == b
                                boundary += value > rhs[shape]
        print('external character', 'sign' if odd else 'trivial',
              'products', trials, 'positive inputs', positive, 'strict', strict,
              'full-length failures', boundary)


def refactor(core, tau, psi, d, r, w):
    k = len(core)
    to_place = d-r
    new = list(tau)
    for i in range(k):
        ceiling = psi[i] if i == 0 else min(psi[i], core[i-1])
        assert ceiling >= tau[i]
        take = min(ceiling - tau[i], to_place)
        new[i] += take
        to_place -= take
    assert not to_place
    pi = tuple(new)
    assert horizontal(pi, core, d)
    assert horizontal(psi, pi, w-d+r)
    assert all(x >= y for x, y in zip(pi, tau))
    return pi


def test_refactor():
    trials = lengthening = coincidences = 0
    for s, k in product(range(1, 5), range(1, 5)):
        for rho in partitions(k*(s-1)):
            if len(rho) > k:
                continue
            core = add_column(rho, k)
            for r in range(s+1):
                for w in (3*s + 1, 3*s + 3):
                    for d in sorted({s+1, w-s-r}):
                        before = Counter()
                        after = Counter()
                        for tau in extensions(core, r):
                            if len(tau) > k:
                                continue
                            for psi in extensions(tau, w):
                                pi = refactor(core, tau, psi, d, r, w)
                                before[psi] += 1
                                after[(psi, pi)] += 1
                                trials += 1
                                lengthening += len(psi) > k
                        assert max(before.values()) <= k**r
                        coincidences += sum(x-1 for x in after.values())
    print('two-strip refactorings', trials, 'extra final row', lengthening,
          'repeated outputs', coincidences)


if __name__ == '__main__':
    test_skew()
    test_substitution()
    test_refactor()
