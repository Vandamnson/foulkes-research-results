"""Cauchy grading of common singletons, before specializing to one variable."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ternary-interval"))
from characters import weights, partitions
assert __debug__


def check():
    stats = Counter()
    for d, exps in ((2, (0, 1, 2, 3)), (3, (0, 2, 3, 6)), (2, (0, 1, 5, 6, 7))):
        sites = tuple(product(range(d), range(len(exps))))
        # A row label can use each scalar exponent only once.
        for l in range(1, min(9, len(sites))+1):
            direct = Counter()
            for letters in combinations(sites, l):
                q = tuple(sum(i == j for i, _ in letters) for j in range(d))
                u = tuple(sum(v == j for _, v in letters) for j in range(len(exps)))
                direct[q, u] += 1
            cauchy = Counter()
            for alpha in partitions(l, d):
                if alpha[0] > len(exps):
                    continue
                conjugate = tuple(sum(x > v for x in alpha) for v in range(len(exps)))
                for u, e in weights(conjugate).items():
                    assert sum(x > 0 for x in u) >= alpha[0]
                    for q, f in weights(alpha).items():
                        assert direct[q, u] > 0
                        cauchy[q, u] += e*f
                        stats["simultaneous fine weights"] += 1
                        # Charges measured in scalar steps, with max at most cutoff.
                        for cutoff in range(1, exps[-1]):
                            deltas = [max(0, cutoff-i) for i in range(d)]
                            value = sum(b*x for b, x in zip(u, exps))
                            minus = sum(b*x for b, x in zip(q, deltas))
                            slack = sum(v*(v+1)//2 for v in deltas)
                            excess = sum(b*max(0, x-cutoff) for b, x in zip(u, exps))
                            assert value-minus+slack >= excess
                            cheap = sum(x <= cutoff for x in exps)
                            assert alpha[0] <= cheap+excess
                            stats["charged bounds"] += 1
                            stats["forced expensive letter"] += alpha[0] > cheap
                            stats["tight occupied bound"] += alpha[0] == cheap+excess
                # Shape alpha plus a horizontal strip can be much wider.
                gamma = (alpha[0]+len(exps),)+alpha[1:]
                assert gamma[0] > len(exps)
                stats["wide targets with spare singleton space"] += alpha[0] < len(exps)
            assert cauchy == direct
            stats["full fine characters"] += 1
    for k, v in sorted(stats.items()):
        print(k, v)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    check()
