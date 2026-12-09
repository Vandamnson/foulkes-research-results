"""Check the sizes, intersections, and twenty rectangular comparison queries."""
from functools import cache
from pathlib import Path
from math import comb, isqrt

here = Path(__file__).resolve().parent


@cache
def box(mass, rows, width):
    if mass < 0:
        return 0
    if not mass:
        return 1
    if not rows or not width or mass > rows * width:
        return 0
    return box(mass, rows, width - 1) + box(mass - width, rows - 1, width)


def strict_partitions(n, largest):
    if not n:
        yield ()
    for i in range(min(n, largest), 0, -1):
        for suffix in strict_partitions(n - i, i - 1):
            yield (i,) + suffix


def source_shapes():
    for p in strict_partitions(10, 10):
        # Frobenius arm lengths p_i, leg lengths p_i - 1.
        diagram = {(i, i+j) for i, a in enumerate(p) for j in range(a+1)}
        diagram.update((i+j, i) for i, a in enumerate(p) for j in range(a))
        nu = [sum(x == i for x, _ in diagram) for i in range(10)]
        yield tuple(17-x for x in reversed(nu))
        yield tuple(13+x for x in nu)


six = [list(map(int, line.split())) for line in (here/"six_rows.txt").read_text().splitlines()
       if line[:1].isdigit()]
assert sum(row[1] for row in six) == box(150, 6, 150) == 1229120
assert all(tested == positive + equal and negative == 0
           for r, tested, positive, equal, negative in six)
extra = 0
for line in (here/"tail30.txt").read_text().splitlines():
    r = int(line.split()[0])
    equal, larger, failed = [int(s.split("=")[1]) for s in line.split()[2:]]
    assert failed == 0
    if r > 6:
        independent = 0
        for mass in range(1,31):
            for second in range(1,(150-mass)//2+1):
                # Strip a first column from the r-2 positive tail rows.
                independent += box(mass-(r-2), r-2, second-1)
        assert independent == equal+larger
        extra += independent
assert extra == 664016

# Complement in 10x17, shift by 13^10, and for their intersection use 10x4.
central = box(20,10,17) + box(20,10,20) - box(20,10,4)
assert central == 1001
survivors = set(source_shapes())
records = [tuple(map(int,line.split())) for line in (here/"rectangle_results.txt").read_text().splitlines()]
assert len(records) == len(survivors) == 20
assert {r[:-1] for r in records} == survivors
assert min(r[-1] for r in records) == 21
queries = {tuple(map(int,line.split())) for line in (here/"rectangle_queries.txt").read_text().splitlines()}
assert queries == {tuple(x-6 for x in q) for q in survivors}
assert isqrt(comb(comb(24,9)+8,9)) < (1 << 83)
print("Distinct ordinary comparisons:", 1229120 + extra + central, "of", box(150,10,150))
