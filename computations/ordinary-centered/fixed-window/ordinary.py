"""Compute ordinary weights independently of the shifted mixed series."""
import sys
from pathlib import Path

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base/"paired-sites"))
from ordinary import ordinary, mixed, reductions, symmetric
from counts import multiplicity, exterior
from source import coefficient


def check(a, b, lam):
    p = a+2
    assert sum(lam) == a*b and b <= p
    results = []
    for n, d in [(a, b), (b, a)]:
        z = ordinary(n, d, lam)
        for ref in (p, p+2):
            neg = tuple(i-ref for i in lam if i > ref)
            pos = (ref,)*(n-len(lam))+tuple(ref-i for i in reversed(lam) if i < ref)
            f = multiplicity if ref % 2 else mixed
            assert len(pos)+len(neg) <= n
            assert f(n, pos, neg, ref-d) == z
            if not ref % 2 and neg and neg[0] <= 2:
                assert coefficient(n, pos, len(neg), neg.count(2), ref-d) == z
            for func in (reductions, symmetric, exterior):
                func.cache_clear()
        results.append(z)
    assert 0 <= results[0] <= results[1]
    print("a b p", a, b, p, "lambda", lam, "S T", *results)


if __name__ == "__main__":
    for data in [(4, 5, (8, 8, 4)), (4, 5, (8, 7, 5)), (4, 6, (8, 8, 8)),
                 (4, 6, (10, 8, 6)), (5, 6, (10, 10, 10)), (5, 6, (14, 9, 7)),
                 (5, 7, (16, 12, 7)), (5, 7, (15, 11, 9))]:
        check(*data)
