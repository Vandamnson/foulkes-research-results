"""Exact ranks of simultaneous contractions and the four-position pivots."""
from itertools import combinations
from pathlib import Path
import random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def maps(k,a):
    wedge=[]
    remove=[]
    for i in range(k):
        wedge.append({tuple(sorted(b+(i,))):(-1)**sum(t<i for t in b)*v
                      for b,v in a.items() if i not in b})
        remove.append({tuple(t for t in b if t!=i):(-1)**b.index(i)*v
                       for b,v in a.items() if i in b})
    return wedge,remove


def quadratic(k,h):
    rng=random.Random(173*k+h)
    a=[{b:rng.randrange(1,16) for b in combinations(range(k),h)} for _ in range(2)]
    data=[maps(k,t) for t in a]
    for l in range(2):
        columns=[{(i,b):v for i in range(2) for b,v in data[i][l][j].items()}
                 for j in range(k)]
        assert rank(columns)==k
    last=[{(2*i+j,b):v for i in range(2) for b,v in data[i][0][t].items()}
          for j in range(2) for t in range(k)]
    assert rank(last)==2*k


def special():
    # Three nondegenerate skew vectors and the six Gram entries.
    forms=[{(0,1):1,(2,3):1},{(0,2):1,(1,3):1},{(0,3):1,(1,2):1}]
    da=[]
    for i in range(3):
        for j in range(i,3):
            row={}
            for a,b in ((i,j),(j,i)):
                for q,x in forms[b].items():
                    complement=tuple(t for t in range(4) if t not in q)
                    sign=(-1)**sum(i>j for i in q for j in complement)
                    row[a,complement]=row.get((a,complement),0)+sign*x
            da.append(row)
    assert rank(da)==6
    w=[maps(4,t)[0] for t in forms]
    assert rank(w[0])==4
    blocks=[{(c,b):v for b,v in row.items()} for c in (0,2) for row in w[c]]
    assert rank(blocks)==8
    assert rank(maps(4,{(0,1,2,3):1})[1])==4
    # The quartic is X^4+2Y^4, using the pure powers at each pivot.
    assert rank([{0:1},{5:2}])==2
    assert rank([{0:4},{3:8}])==2
    assert rank([{0:1}])==1
    # First derivatives under the four elementary core matrices
    # on this quartic and one extra scalar on a second quartic.
    assert rank([{(i,c):v for i in (0,1)} for c,v in ((0,4),(1,4),(3,8),(4,8))]
                +[{(1,0):1,(1,4):2}])==5
    print("Gram rank 6, leading rank 8, preliminary ranks 4 2 2 4 1, moment rank 5")


if __name__=="__main__":
    special()
    for k in range(6,12):
        for h in range(2,k-1):
            quadratic(k,h)
        print("k",k,"sizes",2,"through",k-2,"joint ranks",k,"last rank",2*k)
