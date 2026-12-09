"""Cross-check the audit file emitted by full_second_row.cpp. Standard library only."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial, prod
from pathlib import Path
import sys


def partitions(n, cap):
    if n == 0:
        yield ()
        return
    for part in range(min(n, cap), 0, -1):
        for rest in partitions(n - part, part):
            yield (part,) + rest


def dimension(shape, rank):
    padded = shape + (0,) * (rank - len(shape))
    pairs = list(combinations(range(rank), 2))
    return (prod(padded[i] - padded[j] + j - i for i, j in pairs)
            // prod(j - i for i, j in pairs))


def determinant(matrix):
    """Bareiss elimination over the integers."""
    matrix = [row[:] for row in matrix]
    previous, sign = 1, 1
    for k in range(len(matrix) - 1):
        if matrix[k][k] == 0:
            swap = next((i for i in range(k + 1, len(matrix)) if matrix[i][k]), None)
            if swap is None:
                return 0
            matrix[k], matrix[swap] = matrix[swap], matrix[k]
            sign = -sign
        pivot = matrix[k][k]
        for i in range(k + 1, len(matrix)):
            for j in range(k + 1, len(matrix)):
                n = matrix[i][j] * pivot - matrix[i][k] * matrix[k][j]
                matrix[i][j], remainder = divmod(n, previous)
                assert remainder == 0
            matrix[i][k] = 0
        previous = pivot
    return sign * matrix[-1][-1]


def rectangle_trace(rank, width, signed):
    """Cycle average of s_(width^8)(tU+1^8) for the standard S_rank module."""
    needed = width + 8 - 1
    # Each nonnegative coefficient is at most the ungraded dimension.
    radix = 1 << dimension((width,) * 8, rank - 1 + 8).bit_length()
    packed = 0
    for cycle in partitions(rank, rank):
        # Complete functions of the eigenvalues of the standard representation U.
        complete = [1, -1] + [0] * (needed - 1)
        for part in cycle:
            for n in range(part, needed + 1):
                complete[n] += complete[n - part]
        combined = [sum(complete[i] * radix**i * comb(7 + k - i, 7)
                        for i in range(k + 1)) for k in range(needed + 1)]
        jt = [[combined[width - i + j] for j in range(8)] for i in range(8)]
        centralizer = prod(k**m * factorial(m) for k, m in Counter(cycle).items())
        sign = (-1)**(rank - len(cycle)) if signed else 1
        packed += sign * (factorial(rank) // centralizer) * determinant(jt)
    packed, remainder = divmod(packed, factorial(rank))
    assert remainder == 0
    values = {}
    for k in range(8 * width + 1):
        packed, coefficient = divmod(packed, radix)
        values[k] = coefficient
    assert packed == 0
    return values


def three_row_table(inner, outer, width=15):
    """Direct GL3 weight counting and Weyl alternation for (n-width-r,width,r)."""
    cap = width + 1
    coeff = [[[0] * (cap + 1) for _ in range(cap + 1)] for _ in range(outer + 1)]
    coeff[0][0][0] = 1
    for y in range(inner + 1):
        for z in range(inner + 1 - y):
            for degree in range(1, outer + 1):
                for i in range(y, cap + 1):
                    for j in range(z, cap + 1):
                        coeff[degree][i][j] += coeff[degree - 1][i - y][j - z]
    result = []
    for r in range(width + 1):
        total = 0
        for p in permutations(range(3)):
            inversions = sum(p[i] > p[j] for i, j in combinations(range(3), 2))
            y, z = width + p[1] - 1, r + p[2] - 2
            if z >= 0:
                total += (-1)**inversions * coeff[outer][y][z]
        result.append(total)
    return result


def main(path):
    observed_traces, observed_gl3 = {}, {}
    for line in Path(path).read_text().splitlines():
        label, key, *fields = line.split()
        if label == 'trace':
            assert len(fields) == 1 and int(key) not in observed_traces
            observed_traces[int(key)] = int(fields[0])
        else:
            assert label == 'three_rows' and len(fields) == 4 and int(key) not in observed_gl3
            observed_gl3[int(key)] = tuple(map(int, fields))
    expected_traces = {k:v for k,v in rectangle_trace(10, 15, True).items() if k>=10}
    assert expected_traces == observed_traces
    expected_gl3 = zip(*(three_row_table(inner, outer)
                         for inner, outer in [(14, 10), (10, 14), (15, 10), (10, 15)]))
    assert dict(enumerate(expected_gl3)) == observed_gl3
    print("111 weighted source traces agree. Total", sum(expected_traces.values()))
    print("64 individual multiplicities agree with independent GL3 weight counts.")


if __name__ == '__main__':
    main(sys.argv[1])
