"""Verify the second-row-16 source traces and the old/new GL3 multiplicities."""
from pathlib import Path
import sys

from check_second_row import rectangle_trace, three_row_table


def main(path):
    observed_trace = {}
    observed_three_rows = {}
    for line in Path(path).read_text().splitlines():
        label, number, *values = line.split()
        key = int(number)
        if label == 'source_trace':
            assert key not in observed_trace and len(values) == 1
            observed_trace[key] = int(values[0])
        else:
            assert label == 'three_rows' and key not in observed_three_rows and len(values) == 4
            observed_three_rows[key] = tuple(map(int, values))
    ten = rectangle_trace(10, 16, False)
    nine = rectangle_trace(9, 16, False)
    expected_trace = {L: ten[L-6] - nine[L-6] for L in range(16, 135)}
    assert observed_trace == expected_trace
    tables = [three_row_table(inner, outer, 16)
              for inner, outer in [(14, 10), (10, 14), (15, 10), (10, 15)]]
    assert observed_three_rows == dict(enumerate(zip(*tables)))
    print("119 dimension-weighted source sums agree. Total", sum(expected_trace.values()))
    print("68 three-variable multiplicities agree with independent weight counts.")


if __name__ == '__main__':
    main(sys.argv[1])
