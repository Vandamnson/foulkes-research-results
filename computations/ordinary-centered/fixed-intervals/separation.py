"""Check enlarged determinants and all possible pure positions on labeled words."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from runpy import run_path
base = Path(__file__).resolve().parents[1]
cols = run_path(str(base/"tail-transfer"/"columns.py"))
eigen = run_path(str(base/"five-transfer"/"gram.py"))["eigen"]


def test(tall,extra,e,delta):
    E = sum(len(c)-1 for c in tall)
    M = 2*E+6
    l = M-3+delta
    n = M+e
    # The first M positions retain two single boxes, then e retain one.
    kept = [2]*M+[1]*e
    select = tall+[(i,) for i in range(extra)]
    c = len(select)
    degrees = [kept[i]+sum(i in t for t in select) for i in range(n)]
    p = n+c+l+3
    assert sum(degrees)==p-delta+E
    assert sum(d>=2 for d in degrees)>=2*E+6
    old = cols["product_of_minors"](n,select,1)
    Q = cols["product_of_minors"](n+c,[(n+i,)+t for i,t in enumerate(select)],0)
    cols["raising"](Q)
    # Gram inverse for the full family of cubic placements. The e quadratics
    # are left in place in this independent numerical check.
    a,b = eigen(M,e,delta)
    assert min(a,b)>0
    off = (a-b)/(M+1)
    diag = b+off
    w = [((Fraction(1,a)-Fraction(1,b))/(M+1))]*M
    w.append(w[0]+1/b)
    sees = [sum(z*(diag if j==i else off) for i,z in enumerate(w))
            for j in range(M+1)]
    assert sees == [0]*M+[1]
    result = Counter()
    equality = 0
    for word,v in Q.items():
        missing = sum(t!=(0,) for t in word[n:])
        if not missing:
            assert all(0 not in t for t in word[:n])
            result[word[:n]]+=v*sees[-1]
        for i,d in enumerate(degrees):
            if d<2 or any(word[i]): continue
            if missing>d-2: continue
            assert missing==d-2 and i<M
            # All losses must be assigned positions. Residual words have a
            # pure cube at i, one Y at every other position including star.
            assert all(0 not in word[j] for j in range(n) if j!=i)
            assert sees[i]==0
            equality+=1
    assert result==old and equality
    print("p E M e delta",p,E,M,e,delta,"old d=2",degrees.count(2),
          "enlarged words",len(Q),"wrong placements at equality",equality)


if __name__ == "__main__":
    test([],6,0,0)
    test([],6,13,1)
    test([(0,1)],8,4,2)
    test([(0,1,2)],4,2,0)
    test([(0,1),(0,2)],6,3,1)
    test([(0,1),(2,3),(4,5)],4,0,0)
    for M in range(6,28):
        for e in (0,1,2,7,31):
            for d in range(3): assert min(eigen(M,e,d))>0
    print("330 further exact binary Gram tests")
