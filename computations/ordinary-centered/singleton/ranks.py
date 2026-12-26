"""Actual contraction, differentiation and wedge matrices over the rationals."""
from random import Random
from itertools import combinations
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def change(A,i,add):
    return {tuple(sorted(set(t)^{i})):v*(-1)**sum(j<i for j in t)
            for t,v in A.items() if (i not in t)==add}


def test(k):
    rng=Random(k+60)
    A=[{w:rng.randint(-3,3) for w in combinations(range(k),3)} for _ in range(2)]
    def rows(add):
        return [{(j,t):c for j,B in enumerate(A) for t,c in change(B,i,add).items()}
                for i in range(k)]
    def binary(i,shift,d):
        return {(3*j+shift*i,t):c*d for j,B in enumerate(A) for t,c in B.items()
                if d==1 or i==j}

    # Core exponents record the second letter. Cubic coefficients are pure powers.
    v=rank(rows(False))
    b=rank([binary(i,1,1) for i in range(2)])
    a=rank([binary(i,-1,3) for i in range(2)])
    w=rank(rows(True))
    mixed=rank([binary(0,0,1)])
    final=rank([{(3*j+s,t):c for j,B in enumerate(A)
                 for t,c in change(B,i,True).items()}
                for s in range(2) for i in range(k)])
    assert (v,b,a,w,mixed,final)==(k,2,2,k,1,2*k)
    assert 5*comb(k,4)>2*k
    # The source family uses only the first four positions for this witness.
    source=rank([{(j,t):c for j,B in enumerate(({(0,):1},{(1,2,3):1}))
                  for t,c in change(B,i,True).items()} for i in range(k)])
    assert source==k
    print(k,v,b,a,w,mixed,final,source)


if __name__=="__main__":
    print("k D_V B_V A_W C_WU C_WV B_U source")
    for k in range(5,14): test(k)
