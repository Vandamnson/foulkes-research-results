"""Compare the positive constant term with exact finite group character averages."""
from collections import defaultdict
from functools import cache
from itertools import permutations, product

from audit_width_boundary import cycles, invariant


def multiply_generator(series, exponent, charge, max_degree, charge_limit):
    """Multiply a weight series by 1/(1-X^exponent t^charge)."""
    updated = defaultdict(int, series)
    for (weight, old_charge), count in series.items():
        current = weight
        current_charge = old_charge
        while True:
            current = tuple(x + y for x, y in zip(current, exponent))
            current_charge += charge
            if sum(current) > max_degree or abs(current_charge) > charge_limit:
                break
            updated[current, current_charge] += count
    return updated


@cache
def stable_weights(rank, degree):
    """Compute the X-character of A times R, through the specified degree."""
    zero = (0,) * rank
    counts = {(zero, 0): 1}
    charge_limit = degree // 2
    monomials = [weight for weight in product(range(degree + 1), repeat=rank)
                 if 0 < sum(weight) <= degree]
    for weight in monomials:
        if sum(weight) >= 2:
            for charge in (0, -1):
                counts = multiply_generator(counts, weight, charge, degree, charge_limit)
    # All negative charges have been processed. Degree <= degree bounds
    # the total negative charge by floor(degree/2), so this truncation is exact.
    for charge in range(1, charge_limit + 1):
        if charge >= 2:
            counts = multiply_generator(counts, zero, charge, degree, charge_limit)
        for weight in monomials:
            counts = multiply_generator(counts, weight, charge, degree, charge_limit)
    return {weight: count for (weight, charge), count in counts.items() if charge == 0}


def schur_coefficient(shape, weights):
    rank = len(shape)
    result = 0
    for perm in permutations(range(rank)):
        exponent = tuple(shape[i] - i + perm[i] for i in range(rank))
        inversions = sum(perm[i] > perm[j] for i in range(rank) for j in range(i + 1, rank))
        result += (-1)**inversions * weights.get(exponent, 0)
    return result


def main():
    checked = corrections = 0
    degree_limit = 7
    for degree in range(1, degree_limit + 1):
        for parts in cycles(degree):
            tau = tuple(reversed(parts))
            if len(tau) > 4:
                continue
            stable = schur_coefficient(tau, stable_weights(len(tau), degree_limit))
            boundary = degree + tau[0] - 1
            for m in range(max(boundary, len(tau) + 3), boundary + 4):
                correction = int(m == boundary and all(part % 2 == 0 for part in tau[1:]))
                nu = (m,) + tau
                increment = invariant(m, nu) - invariant(m - 1, nu)
                assert increment == stable - correction, (m, tau, increment, stable, correction)
                assert increment >= invariant(m - 1, tau), (m, tau)
                checked += 1
                corrections += correction
    print(f"Checked {checked} exact increments, including {corrections} nonzero corrections.")


if __name__ == "__main__":
    main()
