"""Exact modular column-rank checks of the marked-double-root Koszul map."""

from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import comb


def partition_from_wedge(indices):
    return tuple(exponent - i for i, exponent in reversed(tuple(enumerate(indices))))


def interlacing_partitions(shape):
    return product(*(range(lo, hi + 1) for hi, lo in zip(shape, shape[1:])))


def dual_restriction_rows(b, j):
    """Schur branching computes s_mu(t,t,Y) in the Schur basis in Y."""
    rows = defaultdict(list)
    for indices in combinations(range(b + 1), j + 1):
        shape = partition_from_wedge(indices)
        multiplicities = defaultdict(int)
        for intermediate in interlacing_partitions(shape):
            for tail in interlacing_partitions(intermediate):
                multiplicities[tail] += 1
        for tail, coefficient in multiplicities.items():
            shift = sum(shape) - sum(tail)
            for degree in range(j):
                rows[shift + degree, tail].append((indices, degree, coefficient))
    return rows


def reduce_column(column, pivots, prime):
    while column:
        lead = min(column)
        if lead not in pivots:
            scale = pow(column[lead], -1, prime)
            pivots[lead] = {row: value * scale % prime for row, value in column.items()}
            return
        scale = column[lead]
        for row, value in pivots[lead].items():
            reduced = (column.get(row, 0) - scale * value) % prime
            if reduced:
                column[row] = reduced
            else:
                column.pop(row, None)


def critical_rank(b, j, prime):
    degree = b-j-1
    restriction = dual_restriction_rows(b, j)
    monomials = list(combinations_with_replacement(range(b + 1), degree))
    pivots = {}
    for terms in restriction.values():
        for monomial in monomials:
            column = defaultdict(int)
            for wedge, power, coefficient in terms:
                for k, index in enumerate(wedge):
                    shorter = wedge[:k] + wedge[k+1:]
                    longer = tuple(sorted(monomial + (index,)))
                    row = power, shorter, longer
                    column[row] += (-1)**k * coefficient
            reduce_column({r: v % prime for r, v in column.items() if v % prime},
                          pivots, prime)
    count = (2*b-j) * comb(b-1, j-1) * comb(b+degree, degree)
    assert count == len(restriction) * len(monomials)
    return count, len(pivots)


if __name__ == '__main__':
    prime = 1009
    print(f'b  j  degree  columns  rank_mod_{prime}', flush=True)
    for b in range(3, 8):
        for j in range(1, b):
            degree = b-j-1
            columns = (2*b-j) * comb(b-1, j-1) * comb(b+degree, degree)
            if columns > 7000:
                continue
            count, rank = critical_rank(b, j, prime)
            print(b, j, degree, count, rank, flush=True)
            assert count == rank
