"""Test all preliminary and final matrices with the same tuple over Q."""
from itertools import combinations
from random import Random
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def test(f,k,h,q):
    rng = Random(100000*f+1000*k+10*h+q)
    u = {(c,S): rng.randint(-5,5)
         for c in range(f) for S in combinations(range(k),h)}
    assert all(any(v for (j,S),v in u.items() if j==c) for c in range(f))
    # Contraction and wedge on the alternating factor.
    con, wed = [], []
    for j in range(k):
        con.append({(c,S[:S.index(j)]+S[S.index(j)+1:]): (-1)**S.index(j)*v
                    for (c,S),v in u.items() if j in S})
        wed.append({(c,tuple(sorted(S+(j,)))): (-1)**sum(i<j for i in S)*v
                    for (c,S),v in u.items() if j not in S})
    assert rank(con)==rank(wed)==k
    assert rank([u])==1
    # Directional derivatives and multiplication by linear forms.
    def power(i,c):
        return tuple(sorted((i,)+(c,)*q))
    assert len({power(i,c) for i in range(f) for c in range(f)})==f*f
    assert rank([{((i,)*(q-1),S): q*v for (c,S),v in u.items() if c==i}
                 for i in range(f)])==f
    assert rank([{(power(i,c),S): v for (c,S),v in u.items()}
                 for i in range(f)])==f
    # Assemble all kf directions for the odd translations.
    matrix = [{(power(i,c),S): v for (c,S),v in row.items()}
              for row in wed for i in range(f)]
    assert rank(matrix)==k*f
    return k*f


if __name__ == "__main__":
    for f in (3,4,5):
        for q in (2,3):
            dims = [test(f,k,h,q) for k in range(4,10)
                    for h in range(2,k-1) if 0<=h-q<=k-4]
            print("f q",f,q,"tuples",len(dims),"last ranks",min(dims),"to",max(dims))
