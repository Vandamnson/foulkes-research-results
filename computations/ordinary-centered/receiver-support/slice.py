"""Check the forbidden-subset restriction by exact modular elimination."""
from itertools import combinations
from math import comb

PRIME = 10009


def rank_forbidden(sizes, k, degree, budget):
    n = sum(sizes)
    group = [i for i, length in enumerate(sizes) for _ in range(length)]
    columns = {a: i for i, a in enumerate(combinations(range(n), degree))}
    width = len(columns)
    pivots = {}
    count = 0
    for chosen in combinations(range(n), k):
        if k - len({group[i] for i in chosen}) <= budget:
            continue
        count += 1
        if len(pivots) == width:
            continue
        row = [0] * width
        for a in combinations(chosen, degree):
            row[columns[a]] = 1
        for i in range(width):
            t = row[i] % PRIME
            if not t:
                continue
            if i in pivots:
                row = [(x - t*y) % PRIME for x, y in zip(row, pivots[i])]
            else:
                inv = pow(t, -1, PRIME)
                pivots[i] = [x*inv % PRIME for x in row]
                break
    assert len(pivots) == width == comb(n, degree)
    return count, width


def run():
    print("groups  k  degree  allowed_excess  forbidden_sets  rank=columns (mod 10009)")
    for sizes in [(4,1,1,1,1), (2,2,2,1,1), (2,2,2,2,1),
                  (3,2,2,1,1), (5,1,1,1,1), (4,2,2,1,1,1,1), (2,2,2,2,2,1,1),
                  (1,4,3,2,0,1,1), (1,1,1,1,1,1,6)]:
        n = sum(sizes)
        e = n - len(sizes)
        for length in sorted({1, 2, len(sizes) - e}):
            if not 1 <= length <= len(sizes) - e:
                continue
            k = len(sizes) - length + 1
            for budget in (0, 1):
                degree = e - 3
                assert k >= e+1 and n-k >= degree
                rows, rank = rank_forbidden(sizes, k, degree, budget)
                print("".join(map(str, sizes)), k, degree, budget, rows, rank)


if __name__ == "__main__":
    run()
