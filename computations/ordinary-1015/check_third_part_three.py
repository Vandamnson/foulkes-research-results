"""Cross-check the third-row-three formula against exact ternary weights."""

from functools import cache
from itertools import permutations


@cache
def gaussian(total, selected):
    if selected == 0 or selected == total:
        return (1,)
    left = gaussian(total - 1, selected)
    right = gaussian(total - 1, selected - 1)
    result = [0] * (selected * (total - selected) + 1)
    for i, value in enumerate(left):
        result[i] += value
    for i, value in enumerate(right, start=total - selected):
        result[i] += value
    return tuple(result)


def shifted_sum(destination, term, shift, sign=1):
    for i, value in enumerate(term, start=shift):
        destination[i] += sign * value


def formula(a, b):
    result = [0] * (a * b - 2)
    d = b - a
    if d == 0:
        return result
    n = a - 1
    size = a + b - 2
    first = gaussian(size - 1, n)
    for u in range(d):
        for v in range(a - 3):
            shifted_sum(result, first, a + u + v)
    for u in range(d - 1):
        shifted_sum(result, gaussian(size - 2, n), 2 * a - 2 + u)
        shifted_sum(result, gaussian(size - 2, n - 2), 2 * a - 2 + u + d, -1)
    return result


def ternary_weights(outer, inner, max_y):
    # Multisets of inner-degree monomials. The absent x exponent follows
    # from homogeneity; only z exponents up to three enter the alternation.
    table = [[[0] * (max_y + 1) for _ in range(4)] for _ in range(outer + 1)]
    table[0][0][0] = 1
    for z in range(min(3, inner) + 1):
        for y in range(inner - z + 1):
            for k in range(1, outer + 1):
                for t in range(z, min(3, inner * k) + 1):
                    dst = table[k][t]
                    src = table[k - 1][t - z]
                    for s in range(y, min(max_y, k * inner - t) + 1):
                        dst[s] += src[s - y]
    return table[-1]


def multiplicity(weights, parts):
    value = 0
    for perm in permutations(range(3)):
        alpha = [part + perm[i] - i for i, part in enumerate(parts)]
        if min(alpha) < 0:
            continue
        inversions = sum(perm[i] > perm[j] for j in range(3) for i in range(j))
        value += (-1) ** inversions * weights[alpha[2]][alpha[1]]
    return value


def check_pair(a, b):
    expected = formula(a, b)
    assert expected == expected[::-1], (a, b, "center")
    last_r = (a * b - 3) // 2
    source = ternary_weights(a, b, last_r + 1)
    target = ternary_weights(b, a, last_r + 1)
    checked = 0
    for r in range(3, last_r + 1):
        parts = (a * b - r - 3, r, 3)
        actual = multiplicity(target, parts) - multiplicity(source, parts)
        predicted = expected[r] - expected[r - 1]
        assert actual == predicted and actual >= 0, (a, b, parts, actual, predicted)
        checked += 1
    return checked


if __name__ == "__main__":
    pairs = [(a, b) for a in range(3, 10) for b in range(a, a + 7)]
    pairs.append((10, 15))
    tested = sum(check_pair(a, b) for a, b in pairs)
    print(f"Passed {tested} three-row multiplicity comparisons across {len(pairs)} pairs.")
