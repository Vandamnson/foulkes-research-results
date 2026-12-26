"""Compare the ordinary and signed models for several widths at one small pair."""
from pathlib import Path
from runpy import run_path
base = Path(__file__).resolve().parents[1]
helpers = run_path(str(base/"consecutive-window"/"ordinary.py"))
ordinary = helpers["ordinary"]
mixed = helpers["mixed"]
multiplicity = helpers["multiplicity"]


def check(lam):
    a,b = 5,6
    assert sum(lam)==a*b and len(lam)<=a
    vals = []
    for n,d in ((a,b),(b,a)):
        actual = ordinary(n,d,lam)
        for m in (2,3,4):
            p = b-m
            calc = mixed if p%2==0 else multiplicity
            alpha = tuple(x-p for x in lam if x>p)
            beta = (p,)*(n-len(lam))+tuple(p-x for x in reversed(lam) if x<p)
            assert len(alpha)+len(beta)<=n
            assert actual==calc(n,beta,alpha,p-d)
            assert actual==calc(n,alpha,beta,d-p)
            for name in ("reductions","symmetric","exterior"):
                helpers[name].cache_clear()
        vals.append(actual)
    assert 0<=vals[0]<=vals[1]
    print(lam,*vals)


if __name__ == "__main__":
    print("a b = 5 6, m = 2 3 4, shape S T")
    for lam in ((16,6,4,4),(14,8,4,4),(14,10,3,3),(12,10,4,4),
                (17,5,4,3,1),(16,7,4,2,1),(14,7,7,2)):
        check(lam)
