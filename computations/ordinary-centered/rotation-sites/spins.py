"""Exact spin multiplicities by principal specialization and the weight recurrence."""
from itertools import combinations
from math import prod
from fractions import Fraction as Q


def spins(lam):
    a = lam+(0,)*(7-len(lam))
    top = sum((3-i)*n for i, n in enumerate(a))
    pairs = [(j-i, a[i]-a[j]+j-i) for i, j in combinations(range(7), 2)]
    pol = [1]+[0]*(2*top)
    for den, num in pairs:
        if den == num:
            continue
        for k in range(2*top, num-1, -1):
            pol[k] -= pol[k-num]
        for k in range(den, 2*top+1):
            pol[k] += pol[k-den]
    assert pol == pol[::-1]
    assert sum(pol) == prod(Q(num, den) for den, num in pairs)
    out = [pol[top+j]-(pol[top+j+1] if j < top else 0) for j in range(top+1)]
    assert min(out) >= 0 and sum((2*j+1)*v for j, v in enumerate(out)) == sum(pol)
    return out


def direct(end):
    weights = [[0]*(6*n+1) for n in range(end+1)]
    weights[0][0] = 1
    for i in range(7):
        for n in range(1, end+1):
            for j, v in enumerate(weights[n-1]):
                weights[n][j+i] += v
    for n, row in enumerate(weights):
        diff = [row[j]-(row[j+1] if j+1 < len(row) else 0)
                for j in range(3*n, 6*n+1)]
        assert diff == spins((n,))
    return [j for j, row in enumerate(weights)
            if j >= 1 and row[3*j] > row[3*j+1]]


if __name__ == "__main__":
    degrees = direct(60)
    print("two character methods agree through 60, first invariant degrees", degrees[:12])
    assert 2 in degrees and 15 in degrees
    for n in (100, 201, 400, 801):
        for tail in [(), (1,), (2, 1, 1), (4, 3, 2, 1), (5, 4, 3, 2, 1, 1)]:
            row = spins((n,)+tail)
            m = n//20
            ratios = [Q(row[j], n**3*(2*j+1)) for j in range(m+1)]
            assert min(ratios) > 0
            print("l", n, "tail", tail, "through spin", m, "fixed", row[0],
                  "least scaled multiplicity", format(float(min(ratios)), ".8g"))
