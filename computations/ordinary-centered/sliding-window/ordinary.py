"""Compare ordinary characters with both orientations of signed shifts."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"paired-sites"))
from ordinary import ordinary, mixed, symmetric, reductions
from counts import multiplicity, exterior


def check(a,b,lam):
    assert sum(lam)==a*b and len(lam)<=a
    vals = []
    for n,m in ((a,b),(b,a)):
        actual = ordinary(n,m,lam)
        for p in range(a+1,b):
            calc = mixed if p%2==0 else multiplicity
            plus = tuple(x-p for x in lam if x>p)
            minus = (p,)*(n-len(lam))+tuple(p-x for x in reversed(lam) if x<p)
            assert len(minus)+len(plus)<=n
            assert actual==calc(n,minus,plus,p-m)
            assert actual==calc(n,plus,minus,m-p)
            for table in (reductions,symmetric,exterior):
                table.cache_clear()
        vals.append(actual)
    print("a b",a,b,"widths",tuple(range(a+1,b)),lam,"S T",*vals)
    assert 0<=vals[0]<=vals[1]


if __name__ == "__main__":
    for case in [(2,4,(6,2)),(2,5,(8,2)),(2,6,(8,4)),
                 (3,5,(8,6,1)),(3,5,(7,7,1)),(3,5,(9,4,2)),
                 (3,6,(10,6,2)),(3,6,(9,6,3)),(3,6,(10,8)),
                 (4,6,(10,8,4,2)),(4,6,(9,8,7)),(4,6,(10,10,4))]:
        check(*case)
