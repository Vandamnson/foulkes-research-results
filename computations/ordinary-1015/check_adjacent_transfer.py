"""Compare ordinary adjacent transfer with the original two plethysms."""

from collections import defaultdict

from check_hook_tail_gap import ordinary_multiplicities


def main():
    cases = []
    requested = defaultdict(set)
    for a in (6, 7, 8, 9):
        for b in (a+2, a+3, a+5):
            tails = [(w, u) for u in range(1, a+2) for w in range(u, 3*a+3-2*u)]
            tails += [(w, u, z) for u in (1, 2, 3) for z in range(1, u+1)
                      for w in (u, a, a+2, 3*a+2-2*u-z) if w >= u]
            cases.extend((a, b, nu, 0) for nu in set(tails))
            cases.append((a, b, (a+1, a+1), -1))
    for a, b, nu, correction in cases:
        for small, large in [(a, b), *((n-1, n) for n in range(a+1, b+1))]:
            requested[small, large, len(nu)].add(nu)
    values = {}
    for (small, large, length), tails in requested.items():
        ordered = sorted(tails)
        shapes = [(small*large-sum(nu), *nu) for nu in ordered]
        assert all(shape[0] >= shape[1] for shape in shapes)
        source = ordinary_multiplicities(small, large, shapes)
        target = ordinary_multiplicities(large, small, shapes)
        for nu, s, t in zip(ordered, source, target):
            values[small, large, nu] = t-s
    for a, b, nu, correction in cases:
        diagonal_sum = sum(values[n-1, n, nu] for n in range(a+1, b+1))
        actual = values[a, b, nu]
        assert diagonal_sum+correction == actual, (a, b, nu, actual, diagonal_sum)
    interior = sum(c == 0 for a, b, nu, c in cases)
    print(f"{interior} exact adjacent identities; {len(cases)-interior} sharp "
          f"corrections; {len(values)} distinct ordinary gaps evaluated directly.")


if __name__ == "__main__":
    main()
