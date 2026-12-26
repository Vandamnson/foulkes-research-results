"""Paired alternating coefficients, actual maps for the five systems over Q."""
from itertools import combinations
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def move(A,i,out):
    return {tuple(sorted(set(t)^{i})):v*(-1)**sum(j<i for j in t)
            for t,v in A.items() if (i in t)==out}


def test(k):
    rng=Random(613+k)
    pair={(0,1):1,(2,3):1}
    four=[{w:rng.randint(-4,4) for w in combinations(range(k),4)} for _ in range(2)]
    wedge=four if k>=6 else [pair,pair]
    q=3 if k>=6 else 1
    def rows(out):
        forms=four if out else wedge
        return [{(j,t):c for j,B in enumerate(forms) for t,c in move(B,i,out).items()}
                for i in range(k)]
    def binary(i,deriv):
        return {(3*j+(-i if deriv else i),t):c*(3 if deriv else 1)
                for j,B in enumerate(four) for t,c in B.items() if not deriv or j==i}

    D=rank(rows(True))
    Bv=rank([binary(i,False) for i in range(2)])
    Aw=rank([binary(i,True) for i in range(2)])
    C=rank(rows(False))
    mix=rank([binary(0,False)])
    last=rank([{(q*j+s,t):c for j,B in enumerate(wedge)
                for t,c in move(B,i,False).items()}
               for s in range(2) for i in range(k)])
    assert (D,Bv,Aw,C,mix,last)==(k,2,2,k,1,2*k)
    if k==5:
        assert rank([move(pair,i,False) for i in range(5)])==5
    print(k,D,Bv,Aw,C,mix,last)


if __name__=="__main__":
    print("k D_V B_V A_W C_WU C_WV B_U")
    for k in range(5,12): test(k)
