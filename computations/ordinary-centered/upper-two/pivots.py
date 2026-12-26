"""Last square minor, the five preliminary systems and the cubic Pfaffian."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def test(f,k):
    # A_i is the complement form to a perfect matching, with all
    # coefficients nonzero. The square minor reads a_j wedge A_i.
    support = [tuple(j for j in range(k) if j not in (i,i+1))
               for i in range(0,k,2)]
    W = [{tuple(sorted(S+(j,))): (-1)**sum(t<j for t in S)
          for S in support if j not in S} for j in range(k)]
    assert rank(W)==k
    final = [{(i,S):x for S,x in row.items()} for i in range(f) for row in W]
    assert rank(final)==f*k
    # The cubic is diagonal with nonzero coefficients.
    assert rank([{tuple(t for t in range(k) if t!=j): (-1)**j} for j in range(k)])==k
    assert rank([{(i,)*4:i+1} for i in range(f)])==f
    assert rank([{(i,)*2:3*(i+1)} for i in range(f)])==f
    assert rank([{(0,0,0):1}])==1


def ternary():
    M = [[None,(2,-1),(1,1)],[(2,1),None,(0,-1)],[(1,-1),(0,1),None]]
    rows = []
    for i in range(3):
        for j in range(3):
            for h in range(3):
                r = Counter()
                for p in permutations(range(3)):
                    if p[i]!=j:
                        continue
                    sign = (-1)**sum(s>t for l,s in enumerate(p) for t in p[l+1:])
                    w = [h]
                    for l in range(3):
                        if l==i:
                            continue
                        if M[l][p[l]] is None:
                            break
                        z,x = M[l][p[l]]
                        w.append(z)
                        sign *= x
                    else:
                        r[tuple(sorted(w))] += sign
                rows.append(r)
    assert rank(rows)==10


if __name__ == "__main__":
    for f in (2,3,4):
        for k in range(4,51,2):
            test(f,k)
    print("72 simultaneous matrices, all square ranks k*f")
    ternary()
    print("ternary Pfaffian differential rank 10")
