"""Test simultaneous wedge, contraction and polynomial pivot ranks over Q."""
from itertools import combinations
from math import comb
from random import Random
from pathlib import Path
from runpy import run_path
base = Path(__file__).resolve().parents[1]
helpers = run_path(str(base/"alternating-pair"/"ranks.py"))
rank,move = helpers["rank"],helpers["move"]


def test(m,k):
    h = m+2
    rng = Random(781*m+k)
    forms = [{w:rng.randint(-4,4) for w in combinations(range(k),h)} for _ in range(2)]
    def rows(out):
        return [{(j,t):c for j,B in enumerate(forms) for t,c in move(B,i,out).items()}
                for i in range(k)]
    def binary(i,deriv):
        return {(3*j+(-i if deriv else i),t):c*(3 if deriv else 1)
                for j,B in enumerate(forms) for t,c in B.items() if not deriv or j==i}
    D = rank(rows(True))
    Bv = rank([binary(i,False) for i in range(2)])
    Aw = rank([binary(i,True) for i in range(2)])
    C = rank(rows(False))
    mix = rank([binary(0,False)])
    last = rank([{(3*j+s,t):c for j,B in enumerate(forms)
                  for t,c in move(B,i,False).items()}
                 for s in range(2) for i in range(k)])
    assert (D,Bv,Aw,C,mix,last)==(k,2,2,k,1,2*k)
    print(m,k,D,Bv,Aw,C,mix,last)


if __name__ == "__main__":
    print("m k D_V B_V A_W C_WU C_WV B_U")
    for k in range(7,12):
        for m in range(3,k-3): test(m,k)
    for k in range(7,151):
        for m in range(3,k-3):
            h = m+2
            I = range(m,k+1,2)
            assert 2*min(comb(k-1,h),comb(k-1,h-1))>k-1
            assert min(comb(k,h-1),comb(k,h+1))>=k
            assert comb(k,m)+2*comb(k,h)>k*(k-1)+2
            assert 4*comb(k,h)>=2*k*(k-1)
            assert 3*comb(k,h)>k*k+4+len(I)
    print("dimension, loss and rank thresholds for 7<=k<=150, 3<=m<=k-4")
