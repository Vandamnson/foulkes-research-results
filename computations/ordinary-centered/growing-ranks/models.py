"""Compare direct and mixed characters on small shapes in both parities."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product


def weak(total, length):
    if length == 1:
        yield total,
    else:
        for first in range(total + 1):
            for other in weak(total - first, length - 1):
                yield (first,) + other


@lru_cache(None)
def weyl(rank):
    """Exponent shifts and signs of the alternating Weyl numerator."""
    terms = []
    for perm in permutations(range(rank)):
        diff = tuple(i - j for i, j in enumerate(perm))
        inversions = sum(x > y for i, x in enumerate(perm) for y in perm[i + 1:])
        terms.append((diff, (-1)**inversions))
    return terms


def direct(sites, degree, rank):
    """Count all multisets independently of the mixed computation."""
    weights = Counter()
    for lst in combinations_with_replacement(weak(degree, rank), sites):
        weights[tuple(map(sum, zip(*lst)))] += 1
    return weights


def highest(weights, part):
    return sum(sign * weights[tuple(x - y for x, y in zip(part, diff))]
               for diff, sign in weyl(len(part)))


@lru_cache(None)
def mixed(sites, shift, pos, neg, odd, limit):
    """Symmetric or exterior site character, followed by the relation factors."""
    rows = [Counter() for _ in range(sites + 1)]
    rows[0][(0,) * (pos + neg)] = 1
    for level in range(limit + 1):
        for x, y in product(weak(level + shift, pos), weak(level, neg)):
            order = range(sites - 1, -1, -1) if odd else range(sites)
            for count in order:
                for w, c in rows[count].items():
                    if sum(w[pos:]) + level <= limit:
                        nxt = tuple(a + b for a, b in zip(w, x + y))
                        rows[count + 1][nxt] += c
    weights = rows[sites]
    for i in range(pos):
        for j in range(pos, pos + neg):
            for w, c in list(weights.items()):
                if c and sum(w[pos:]) < limit:
                    v = list(w)
                    v[i] += 1
                    v[j] += 1
                    weights[tuple(v)] -= c
    return weights


def highest_mixed(weights, mu, alpha):
    ans = 0
    for dx, sx in weyl(len(mu)):
        for dy, sy in weyl(len(alpha)):
            w = tuple(x - y for x, y in zip(mu + alpha, dx + dy))
            ans += sx * sy * weights[w]
    return ans


for a, b, limit in ((2, 3, 3), (2, 4, 4), (3, 4, 5), (3, 5, 3), (4, 5, 4)):
    source, target = direct(a, b, a), direct(b, a, a)
    checks = totals = 0
    for part in source:
        if tuple(sorted(part, reverse=True)) != part:
            continue
        alpha = tuple(x - b for x in part if x > b)
        beta = tuple(b - x for x in part[::-1] if x < b)
        d = sum(alpha)
        if not 0 < d <= limit:
            continue
        for weights, sites in ((source, a), (target, b)):
            shift = sites - a
            mu = (b,) * shift + beta
            alt = mixed(sites, shift, len(mu), len(alpha), b % 2, limit)
            left = highest(weights, part)
            right = highest_mixed(alt, mu, alpha)
            assert left == right >= 0, (a, b, part, sites, left, right)
            checks += 1
            totals += left
    print((a, b), "d <=", limit, "coefficients", checks, "sum", totals)
    mixed.cache_clear()
