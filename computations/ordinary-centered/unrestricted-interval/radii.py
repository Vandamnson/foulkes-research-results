"""Integer base-two logs. Check finite sums before and after scaling."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
assert __debug__


def check():
    stats = Counter()
    for W in (9, 30, 190):
        for flips in ((W+1, -W-4), (-W-1, -W-3), (W+3, W+5)):
            peak = tuple(int(v > 0) for v in flips)
            bits = list(product((0, 1), repeat=len(flips)))
            logz = {I: W-sum(abs(b) for b, i, h in zip(flips, I, peak) if i != h)
                    for I in bits}
            F = 11
            for beta in ((1, 2, W+2), (1, W-1, W+3), (1, W+4, W+4)):
                def weight(I, u):
                    return Q(2)**(logz[I]-sum(b*x for b, x in zip(beta, u)))
                def cap(c):
                    for u in product(range(c+1), repeat=len(beta)):
                        if sum(u) <= c:
                            yield u
                sums = {d: sum(weight(I, u) for I in bits for u in cap(F-sum(I)+d))
                        for d in range(-1, 2)}
                Lplus, Lminus = sums[-1], sums[1]
                def pairsums(values):
                    # Pairwise summation limits the size of intermediate denominators.
                    while len(values) > 1:
                        values = [a+b for a, b in zip(values[::2], values[1::2])] + (
                            values[-1:] if len(values)%2 else [])
                    return values[0] if values else Q(0)
                counts = Counter()
                grouped = Counter()
                for I in bits:
                    dist = sum(i != j for i, j in zip(I, peak))
                    local = Counter()
                    for u in cap(F-sum(I)):
                        w = weight(I, u)
                        occ = w/(1+(-1)**dist*w)
                        local[occ] += 1
                        for i, v in enumerate(u):
                            if v and beta[i] > W:
                                grouped[i, occ] += v
                    counts[I] = pairsums([c*v for v, c in local.items()])
                moments = [pairsums([c*v for (i, v), c in grouped.items() if i == j])
                           for j in range(len(beta))]

                for j, b in enumerate(flips):
                    q = Q(2)**(W-abs(b))
                    opp = sum(counts[I] for I in bits if I[j] != peak[j])
                    bound = (Lplus if b < 0 else Lminus)*Q(2)**(-abs(b))
                    assert opp*(1-q) <= bound
                    stats["exact bit toggles"] += 1
                for i, b in enumerate(beta):
                    if b > W:
                        x = Q(2)**(-b)
                        assert moments[i]*(1-x)*(1-2**W*x) <= x*Lplus
                        stats["marked-axis deletions"] += 1
                for d in (2, 3, 5):
                    for s in range(1, d+1):
                        T = sum(weight(I, u)**s for I in bits for u in cap(F-sum(I)))
                        normalized = T/(Lplus**d)
                        assert normalized <= Q(2)**((s-1)*W)*sums[0]/(Lplus**d)
                        assert normalized <= Q(2)**((s-d)*W)*16**d
                        stats["normalized cycle sums"] += 1
                        stats["raw sums above 10^100"] += T > 10**100
    for k, v in sorted(stats.items()):
        print(k, v)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    check()
