"""Test the marked transfer after symmetrizing all output slots."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
root = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/"gradient-lift"))
sys.path.insert(0,str(root/"tangent-transfer"))
from staircase import powers, balanced, sub, rank as modular
from three import rank
from square import single, basis
assert __debug__


def columns(a,b,wt):
    for z in powers(len(wt),b-1):
        rem = sub(wt,z)
        if min(rem)<0:
            continue
        for m in basis(a-1,b,rem):
            col = Counter()
            for seq in product(*(single(f) for f in m)):
                u = [0]*len(wt)
                c = 1
                w = [z]
                for j,v,g in seq:
                    u[j] += 1
                    w.append(g)
                    c *= v
                col[tuple(u),tuple(sorted(w,reverse=True))] += c
            yield col


def check(a,b,h,mod=False):
    wt = balanced(a*b-1,h)
    cols = list(columns(a,b,wt))
    r = (modular if mod else rank)(cols)
    print(a,b,h,wt,"mod 10009" if mod else "rational","marked dimension",len(cols),
          "rank",r,"kernel bound",len(cols)-r,flush=True)
    assert r==len(cols) if b>=a else r<len(cols) and not mod


if __name__=="__main__":
    for a,b,h in [(3,2,3),(2,2,2),(3,3,3),(3,4,3),(4,4,3)]:
        check(a,b,h)
    check(4,4,4,True)
