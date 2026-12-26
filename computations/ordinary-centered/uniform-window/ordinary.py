"""Compare direct ordinary characters with mixed characters at adjacent widths."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base/"paired-sites"))
from ordinary import ordinary, mixed, reductions, symmetric
from counts import multiplicity, exterior


def check(a, b, lam):
    assert len(lam) <= a and sum(lam) == a*b and a < b
    assert tuple(sorted(lam, reverse=True)) == lam
    vals = []
    for n, m in ((a, b), (b, a)):
        actual = ordinary(n, m, lam)
        for p in (b, b+1):
            excess = tuple(x-p for x in lam if x > p)
            deficit = (p,)*(n-len(lam))+tuple(p-x for x in reversed(lam) if x < p)
            assert len(excess)+len(deficit) <= n
            calc = multiplicity if p % 2 else mixed
            assert calc(n, deficit, excess, p-m) == actual
            for table in (reductions, symmetric, exterior):
                table.cache_clear()
        vals.append(actual)
    assert 0 <= vals[0] <= vals[1]
    print("a b gap", a, b, b-a, lam, "S T", *vals)


if __name__ == "__main__":
    for case in [(3,4,(6,4,2)), (3,5,(8,6,1)), (3,5,(9,4,2)),
                 (3,6,(9,9)), (3,6,(10,8)), (3,4,(7,4,1)),
                 (4,5,(9,8,3)), (4,6,(9,8,7)), (4,6,(10,10,4)),
                 (4,5,(8,7,5)), (4,6,(9,9,6)), (5,6,(10,10,10))]:
        check(*case)
