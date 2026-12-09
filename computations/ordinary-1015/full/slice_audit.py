"""Compare full source coefficients against independent symmetric-group traces."""
from argparse import ArgumentParser
from itertools import combinations, combinations_with_replacement
from math import prod
from mmap import ACCESS_READ, mmap
from pathlib import Path
import sys

from audit import rank

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from check_second_row import rectangle_trace


def check(data, width, traces):
    rows = range(8)
    pairs = tuple(combinations(rows, 2))
    denominator = prod(j - i for i, j in pairs)
    sums = {first: 0 for first in traces}
    count = 0
    coefficient_mask = (1 << 128) - 1
    for increasing_tail in combinations_with_replacement(range(width + 1), 8):
        first = 150 - width - sum(increasing_tail)
        if first not in sums:
            continue
        tail = increasing_tail[::-1]
        offset = 16 * rank((first, width) + tail)
        previous = int.from_bytes(data[offset:offset + 16], 'little')
        current = int.from_bytes(data[offset + 16:offset + 32], 'little')
        multiplicity = (current - previous) & coefficient_mask
        if multiplicity:
            dimension = prod(tail[i] - tail[j] + j - i for i, j in pairs) // denominator
            sums[first] += multiplicity * dimension
        count += 1
    if sums != traces:
        raise ArithmeticError([(k, v, sums[k]) for k, v in traces.items() if sums[k] != v])
    print(f'row two {width}: {count} partitions, {len(sums)} traces agree, total {sum(sums.values())}',
          flush=True)


def main(directory):
    if not (directory / 'h10-h15.done').exists():
        raise ValueError('The full source table must be complete')
    signed = rectangle_trace(10, 15, True)
    ten = rectangle_trace(10, 16, False)
    nine = rectangle_trace(9, 16, False)
    with (directory / 'h10-h15.bin').open('rb') as source, mmap(
        source.fileno(), 0, access=ACCESS_READ
    ) as data:
        check(data, 15, {first: signed[first - 15] for first in range(25, 136)})
        check(data, 16, {first: ten[first - 6] - nine[first - 6] for first in range(16, 135)})


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('tables', type=Path)
    main(parser.parse_args().tables)
