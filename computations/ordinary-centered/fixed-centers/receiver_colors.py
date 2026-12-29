"""Independent integer checks for several simultaneous receiver colors.

This uses two calculations. The first differentiates every row assignment
of each determinant and expands the Leibniz rule on each receiver, without
excluding repeated donor choices within a determinant. The other expands
the formal output into marked old minors, then transfers all unmarked pairs.
"""
from collections import defaultdict
from itertools import combinations, permutations, product
from math import prod
from random import Random


def sign(word):
    return (-1) ** sum(x > y for i, x in enumerate(word) for y in word[i + 1:])


def orientations(word, exhaustive=False):
    if exhaustive:
        return permutations(word)
    return sorted({word, word[::-1], word[1:] + word[:1]})


def choices(alphabet, ordered_receivers, omitted):
    """Return (picks, residual omitted tuple, expansion sign) in top-row order."""
    remaining = tuple(x for x in omitted if x not in ordered_receivers)
    missing = tuple(i for i, w in enumerate(ordered_receivers) if w not in omitted)
    for picked in permutations(remaining, len(missing)):
        replacements = dict(zip(missing, picked))
        top = tuple(replacements.get(i, w) for i, w in enumerate(ordered_receivers))
        residual = tuple(x for x in omitted if x not in top)
        permutation = tuple(omitted.index(x) for x in top + residual)
        yield replacements, residual, sign(permutation)


def check_orientation(a, g, r, exhaustive):
    alphabet = tuple(range(a + g))
    count = 0
    for receiver_set in combinations(alphabet, g):
        old = tuple(x for x in alphabet if x not in receiver_set)
        for receivers in orientations(receiver_set, exhaustive):
            receiver_sign = sign(receivers + old)
            for initial in combinations(alphabet, r + g):
                complement = tuple(x for x in alphabet if x not in initial)
                for omitted in orientations(initial, exhaustive):
                    output_sign = sign(omitted + complement)
                    for chosen, residual, expansion_sign in choices(alphabet, receivers, omitted):
                        lookup = {receivers[j]: v for j, v in chosen.items()}
                        replaced = tuple(lookup.get(x, x) for x in complement)
                        old_sign = sign(residual + tuple(sorted(replaced)))
                        assert output_sign * sign(replaced) == (receiver_sign * old_sign
                                * (-1) ** len(chosen) * expansion_sign)
                        count += 1
    return count


def falling(n, k):
    return prod(range(n - k + 1, n + 1)) if k <= n else 0


def dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def determinant(columns, covectors):
    n = len(columns)
    return sum(sign(rows) * prod(covectors[i][j] for i, j in zip(columns, rows))
               for rows in permutations(range(n)))


def direct_differentiation(a, g, r, receivers, brackets, covectors, vectors):
    """Differentiate the transferred product by full signed determinant sums."""
    b = a + g
    alphabet = tuple(range(b))
    old = tuple(x for x in alphabet if x not in receivers)
    n = a - r
    initial = ((a,) * a, (frozenset(old),) * g)
    states = {initial: falling(b, g) ** a}
    for omitted in brackets:
        complement = tuple(x for x in alphabet if x not in omitted)
        orient = sign(omitted + complement)
        following = defaultdict(int)
        for (powers, masks), coeff in states.items():
            if not coeff:
                continue
            for rows in permutations(range(n)):
                terms = {(powers, masks): coeff * orient * sign(rows)}
                for label, row in zip(complement, rows):
                    new_terms = defaultdict(int)
                    for (old_degrees, remaining), scale in terms.items():
                        if label in old:
                            i = old.index(label)
                            degree = old_degrees[i]
                            if degree:
                                new_degrees = list(old_degrees)
                                new_degrees[i] -= 1
                                new_terms[tuple(new_degrees), remaining] += (
                                        degree * covectors[label][row] * scale)
                        else:
                            i = receivers.index(label)
                            for donor in remaining[i]:
                                new_remaining = list(remaining)
                                new_remaining[i] = remaining[i] - {donor}
                                new_terms[old_degrees, tuple(new_remaining)] += (
                                        covectors[donor][row] * scale)
                    terms = new_terms
                for state, value in terms.items():
                    following[state] += value
        states = following
    total = 0
    for (powers, masks), coeff in states.items():
        if not coeff:
            continue
        total += (coeff * prod(dot(covectors[i], vectors[i]) ** n for i, n in zip(old, powers))
                  * prod(dot(covectors[i], vectors[w])
                         for w, remaining in zip(receivers, masks) for i in remaining))
    return total


def coefficient_result(a, g, r, receivers, brackets, covectors, vectors):
    """Use receiver marked coefficients, old minors, and the common sign."""
    b = a + g
    alphabet = tuple(range(b))
    old = tuple(x for x in alphabet if x not in receivers)
    k = len(brackets)
    degrees = tuple(sum(x in o for o in brackets) for x in alphabet)
    global_sign = (sign(receivers + old) ** k
                   * (-1) ** (g * k - sum(degrees[w] for w in receivers)))
    states = {(frozenset(),) * g: global_sign}
    for omitted in brackets:
        following = defaultdict(int)
        for selected, residual, expansion_sign in choices(alphabet, receivers, omitted):
            columns = tuple(x for x in old if x not in residual)
            old_minor = sign(residual + columns) * determinant(columns, covectors)
            for masks, coeff in states.items():
                if any(v in masks[j] for j, v in selected.items()):
                    continue
                new_masks = list(masks)
                for j, v in selected.items():
                    new_masks[j] |= {v}
                following[tuple(new_masks)] += coeff * expansion_sign * old_minor
        states = following
    total = 0
    for masks, coeff in states.items():
        if not coeff:
            continue
        term = coeff
        for i in old:
            selected = sum(i in mask for mask in masks)
            old_derivatives = k - degrees[i] + selected
            transferred = g - selected
            term *= falling(b, old_derivatives)
            term *= falling(b - old_derivatives, transferred)
            term *= dot(covectors[i], vectors[i]) ** (b - old_derivatives - transferred)
        term *= prod(dot(covectors[i], vectors[w]) for w, mask in zip(receivers, masks)
                     for i in old if i not in mask)
        total += term
    return total


def check_direct():
    rng = Random(7632921)
    count = nonzero = 0
    nonzero_by_gap = defaultdict(int)
    for a, g in product(range(2, 6), range(1, 5)):
        for r in range(max(0, a - 3), a):
            for k in range(1, min(a, 4) + 1):
                for trial in range(3):
                    alphabet = tuple(range(a + g))
                    receivers = tuple(rng.sample(alphabet, g))
                    if trial == 0:
                        # Ensure all receivers are omitted, testing common factors.
                        old = tuple(x for x in alphabet if x not in receivers)
                        brackets = tuple(tuple(rng.sample(receivers + tuple(rng.sample(old, r)), g + r))
                                         for _ in range(k))
                    else:
                        brackets = tuple(tuple(rng.sample(alphabet, r + g)) for _ in range(k))
                    covectors = {x: tuple(rng.randrange(-7, 8) for _ in range(a))
                                 for x in alphabet if x not in receivers}
                    vectors = {x: tuple(rng.randrange(-7, 8) for _ in range(a)) for x in alphabet}
                    args = (a, g, r, receivers, brackets, covectors, vectors)
                    direct = direct_differentiation(*args)
                    predicted = coefficient_result(*args)
                    assert direct == predicted, (args, direct, predicted)
                    assert direct == coefficient_result(a, g, r, receivers[::-1], brackets, covectors, vectors)
                    count += 1
                    if direct:
                        nonzero += 1
                        nonzero_by_gap[g] += 1
    return count, nonzero, dict(nonzero_by_gap)


def check_counts():
    count = 0
    for g in range(2, 16):
        for p in range(20):
            for h in range(10):
                D = 100
                common = D - g + 1 - h - p
                assert common >= 0
                assert h + common <= D - (g - 1)
                assert h + common + 1 <= D
                assert h + common + 2 <= D or (g == 2 and p == 0)
                # A center has at least two omissions, loses at most g-1
                # powers before its last transfer, and comes after private donors.
                assert D + 2 - (g - 1) > h + common + 2 + p - 1
                count += 1
    return count


if __name__ == "__main__":
    exact = sum(check_orientation(a, g, r, True)
                for a in range(2, 4) for g in range(1, 4) for r in range(a))
    varied = sum(check_orientation(a, g, r, False)
                 for a, g in [(4, 2), (4, 3), (5, 2), (5, 3), (4, 4)]
                 for r in range(a))
    print("all orderings, a up to 3 and g up to 3:", exact)
    print("further orientation cases:", varied)
    print("integer differential tests (total, nonzero, nonzero by gap):", check_direct())
    print("private and common donor counts:", check_counts())
