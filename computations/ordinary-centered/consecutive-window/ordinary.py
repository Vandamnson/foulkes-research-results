"""Compare ordinary characters with widths at and below a in both orientations."""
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
        for p in range(max(1,a-2),a+1):
            calc = mixed if p%2==0 else multiplicity
            plus = tuple(x-p for x in lam if x>p)
            minus = (p,)*(n-len(lam))+tuple(p-x for x in reversed(lam) if x<p)
            assert len(minus)+len(plus)<=n
            assert actual==calc(n,minus,plus,p-m)
            assert actual==calc(n,plus,minus,m-p)
            for table in (reductions,symmetric,exterior):
                table.cache_clear()
        vals.append(actual)
    print("a b",a,b,"widths",tuple(range(max(1,a-2),a+1)),lam,"S T",*vals)
    assert 0<=vals[0]<=vals[1]


if __name__ == "__main__":
    for case in [(2,3,(4,2)),(2,3,(5,1)),(3,4,(8,4)),(3,4,(6,4,2)),
                 (3,4,(5,4,3)),(3,4,(6,3,3)),(4,5,(8,8,2,2)),
                 (4,5,(9,7,4)),(4,5,(8,6,4,2)),(4,5,(6,6,6,2)),
                 (5,6,(10,8,6,6)),(5,6,(12,10,8))]:
        check(*case)
