"""Compare both orientations directly with the mixed characters at the rectangle."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base/"paired-sites"))
from ordinary import ordinary, mixed, reductions, symmetric
from counts import multiplicity, exterior


def test(a, lam):
    b = a+1
    assert sum(lam) == a*b
    vals = []
    for n, m in ((a, b), (b, a)):
        actual = ordinary(n, m, lam)
        for p in (b, b+(2 if b % 2 else 3)):
            plus = tuple(x-p for x in lam if x > p)
            minus = (p,)*(n-len(lam))+tuple(p-x for x in reversed(lam) if x < p)
            assert len(plus)+len(minus) <= n
            predicted = (multiplicity if p % 2 else mixed)(n, minus, plus, p-m)
            assert actual == predicted
            for cache in (reductions, exterior, symmetric):
                cache.cache_clear()
        vals.append(actual)
    assert 0 <= vals[0] <= vals[1]
    print(a, b, lam, "S T", *vals)


if __name__ == "__main__":
    for a, lam in [(3, (6, 6)), (3, (7, 4, 1)), (3, (6, 4, 2)),
                   (4, (8, 7, 5)), (4, (10, 6, 4)), (4, (11, 6, 3)),
                   (4, (9, 8, 3)), (5, (10, 10, 10)), (5, (11, 10, 9))]:
        test(a, lam)
