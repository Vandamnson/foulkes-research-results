"""Check the positive-series formula against multiset weights of the plethysms."""

from functools import cache
from itertools import product

from check_adjacent_stable_tail import multiply_generator, schur_coefficient
from check_hook_tail_gap import ordinary_multiplicities


@cache
def positive_weights(rank, degree, highest_charge):
    zero = (0,) * rank
    terms = {(zero, 0): 1}
    # Negative charges come first. Their magnitude at this degree is <= degree//2.
    limit = max(degree // 2, highest_charge)
    monomials = [w for w in product(range(degree + 1), repeat=rank) if sum(w) <= degree]
    for w in monomials:
        if sum(w) >= 2:
            terms = multiply_generator(terms, w, -1, degree, limit)
    del terms[zero, 0]
    # Only nonnegative charges follow. A single generator can contribute
    # charge at most highest_charge + degree//2 in a surviving term.
    for charge in range(max(0, highest_charge + degree // 2) + 1):
        for w in monomials:
            if sum(w) + charge >= 2:
                terms = multiply_generator(terms, w, charge, degree, limit)
    slices = {}
    for (weight, charge), value in terms.items():
        slices.setdefault(charge, {})[weight] = value
    return slices


def predicted(a, b, w, tau):
    v = sum(tau)
    slices = positive_weights(len(tau), v, max(0, w-a-1))
    gap = sum(schur_coefficient(tau, slices.get(w-n, {})) for n in range(a+1, b+1))
    boundary = w + v + tau[0] == 2*a+3
    correction = int(boundary and w % 2 == 1 and all(k % 2 == 0 for k in tau[1:]))
    return gap - correction, correction


def main():
    tested = corrected = strict = grown_third = 0
    pairs = [(a, a+d) for a in range(4, 11) for d in (1, 2, 4)]
    pairs += [(16, 20), (17, 18)]
    for a, b in pairs:
        for length in (1, 2):
            if a >= 16 and length == 2:
                continue
            tails = [(u,) for u in range(2, min(11, a+1))] if length == 1 else [
                (u, j) for u in range(2, 6) for j in range(1, u+1) if u+j <= 7]
            shapes = [(a*b-w-sum(tau), w, *tau) for tau in tails
                      for w in range(tau[0], 2*a+4-sum(tau)-tau[0])
                      if a*b-w-sum(tau) >= w]
            if not shapes:
                continue
            source = ordinary_multiplicities(a, b, shapes)
            target = ordinary_multiplicities(b, a, shapes)
            for shape, s, t in zip(shapes, source, target):
                w, tau = shape[1], shape[2:]
                expected, correction = predicted(a, b, w, tau)
                assert t - s == expected and expected >= 0, (a, b, shape, s, t, expected)
                tested += 1
                corrected += correction
                strict += t > s
                grown_third += tau[0] >= 5 and w > a and t > s
    print(f"{tested} ordinary gaps in ranks 3 and 4 across {len(pairs)} pairs; "
          f"{strict} strict; {corrected} nonzero wall corrections; "
          f"{grown_third} strict with third part >=5 and second part >a.")


if __name__ == "__main__":
    main()
