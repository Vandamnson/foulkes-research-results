"""Two different singleton spaces in the dimension-normalized trace estimate."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"leading-interval"))
from transport import dim, feasible, irrep, mass, multiply, possible, schur_dual, split, trials
from balance import points
assert __debug__


def cases(d):
    return [(sm[0], lg[0], n) for sm, lg, n in trials(d)
            if len(sm) == 1 and sum(lg[0]) <= 3]


def check():
    stats = Counter()
    for p, cap in (((1, 2, 2), 2), ((1, 2, 2), 3), ((2, 3, 3), 4)):
        U = tuple(points(p, cap))
        V = tuple((i, 0, 0) for i in range(3))
        assert (0, 0, 0) in U and (0, 1, 0) in U
        for (a, b, e), (c, d, f) in product(cases(len(U)), cases(len(V))):
            for label in ((15, 6, 6), (17, 9, 4)):
                sides, scale = [], []
                for r, s in ((a, c), (b, d)):
                    sides.append(split(multiply(multiply(irrep(label), schur_dual(U, r)),
                                                schur_dual(V, s))))
                    scale.append(dim(r, len(U))*dim(s, len(V)))
                small, large = sides
                supply = mass(small, scale[1])
                demand = mass(large, scale[0])
                edges = {mu: {z for x in possible(U, mu, e) for z in possible(V, x, f)}
                         for mu in small}
                assert feasible(supply, demand, edges)
                stats["two-color integer transports"] += 1
                stats["at least three inserted boxes"] += e+f >= 3
                stats["would lose mass without dimensions"] += (
                    sum(small.values())*scale[1] != sum(large.values())*scale[0])
                stats["tied starting type"] += label[1] == label[2]
                stats["more than one type at each end"] += min(len(small), len(large)) > 1
    for key, value in sorted(stats.items()):
        print(key, value)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    check()
