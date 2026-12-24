"""Vary the number of leading rows and odd center for the same ordinary label."""
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"leading-interval"))
from leading import formula, reference, sites, correction
assert __debug__


def parts(n, top, count):
    if n == 0:
        yield ()
    elif count:
        for v in range(min(top, n), 0, -1):
            for rest in parts(n-v, v, count-1):
                yield (v,)+rest


def check():
    stats = Counter()
    for n in (5, 6, 7):
        for size in range(3, 12):
            for rest in parts(size, 5, n-2):
                if len(rest) < 2:
                    continue
                for B in (rest[0], rest[0]+2, rest[0]+4):
                    mu = (B,)+rest
                    if n*(n+1)-sum(mu) < B:
                        continue
                    values = []
                    for k, f in ((n, n+1), (n, n), (n+1, n)):
                        lam = (k*f-sum(mu),)+mu
                        if lam[0] < B:
                            break
                        want = reference(lam, k, f)
                        values.append(want)
                        seen = set()
                        for t in range(3, min(5, len(lam))+1):
                            for j in (1, 3):
                                if lam[t-1] < j:
                                    continue
                                # Keep the auxiliary alternants small at either endpoint.
                                if sum(max(0, v-j) for v in lam[t:]) > 4:
                                    continue
                                if k-sum(v >= j for v in lam) > 3:
                                    continue
                                got = formula(lam, k, f, j, t, 0)
                                assert want == got, (lam, k, f, t, j, want, got)
                                seen.add(t)
                                stats["expansions at "+str(j)] += 1
                                stats["positive expansions"] += got > 0
                                stats["both excess and deficit"] += (
                                    any(v > j for v in lam[t:]) and
                                    (len(lam) < k or lam[-1] < j))
                                stats["cut through a tie"] += t < len(lam) and lam[t-1] == lam[t]
                        stats["labels with more than one cut"] += len(seen) > 1
                    if len(values) == 3:
                        source, middle, target = values
                        gain, change = target-middle, source-middle
                        assert gain-change == target-source >= 0
                        stats["ordinary adjacent pairs"] += 1
                        stats["positive source"] += source > 0
                        stats["nonzero inner change"] += change != 0
                        stats["strict comparisons"] += target > source
        correction.cache_clear()
        sites.cache_clear()
    for k, v in sorted(stats.items()):
        print(k, v)
    assert min(stats.values()) > 0


if __name__ == "__main__":
    check()
