"""Integer top-degree comparisons in pure-power single-column quotients."""

from fractions import Fraction
from itertools import product


def partitions(k, limit):
    if k == 0:
        yield ()
    else:
        for i in range(1, min(limit, k)+1):
            for tail in partitions(k-i, i):
                yield (i,)+tail


def scores(k, limits):
    sizes = [list(partitions(k, h or k)) for h in limits]
    out = [0]*(3*k+1)
    n = 0
    for a, b, c in product(*sizes):
        n += 1
        degrees = sorted(a+b+c, reverse=True)
        degrees += [0]*(3*k-len(degrees))
        total = 0
        for j, v in enumerate(degrees, 1):
            total += v
            out[j] = max(out[j], total)
    return out, n


def formula(k, j, limits):
    total = Fraction(k*limits.count(None))
    budget = Fraction(j)
    for h in sorted((x for x in limits if x), reverse=True):
        marked = min(budget, Fraction(k, h))
        total += h*marked
        budget -= marked
    return total


def check():
    examples = [(None, 1, 1), (3, 3, 3), (None, 4, 2), (None, None, 2)]
    tested = cases = 0
    errors = [0]*len(examples)
    for k in range(1, 14):
        rows = []
        for i, limits in enumerate(examples):
            attainable, n = scores(k, limits)
            rows.append(attainable)
            tested += n
            for j in range(3, 3*k+1):
                error = formula(k, j, limits)-attainable[j]
                assert 0 <= error <= 3*max(h for h in limits if h)
                errors[i] = max(errors[i], error)
                cases += 1

        for j in range(3, 3*k+1):
            value = max(rows[0][j], rows[1][j])
            upper = max(min(3*k, k+j), min(3*k, 3*j))
            assert 0 <= upper-value <= 3
            mixed_errors.add(upper-value)
    print("three-partition lists", tested, "budget checks", cases)
    for limits, error in zip(examples, errors):
        print(limits, "maximum error", error)
    print("two-test errors", sorted(mixed_errors))
    # At t=0,1/2,1 the two-test maximum violates midpoint concavity.
    gamma = lambda t: max(min(3,1+t),min(3,3*t))
    assert gamma(0)+gamma(1)>2*gamma(Fraction(1,2))


if __name__ == "__main__":
    mixed_errors = set()
    check()
