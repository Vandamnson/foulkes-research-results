"""Joint alternating multiplication and simultaneous pair pivots over Q."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def wedge(form,j):
    return {(X,tuple(sorted(S+(j,)))): (-1)**sum(i<j for i in S)*v
            for (X,S),v in form.items() if j not in S}


def endpoints(f,k,h):
    rng = Random(97531*f+100*k+h)
    def forms(q,r):
        return {((c,)*q,S): rng.choice(tuple(i for i in range(-41,42) if i)) for c in range(f)
                for S in combinations(range(k),r)}
    u,v = forms(1,h-2), forms(3,h)
    assert rank([wedge(u,j) for j in range(k)])==k
    assert rank([{(X,S[:S.index(j)]+S[S.index(j)+1:]): (-1)**S.index(j)*val
                  for (X,S),val in v.items() if j in S} for j in range(k)])==k
    assert rank([{(X[:2],S): 3*val for (X,S),val in v.items() if X[0]==i}
                 for i in range(f)])==f
    assert rank([{(tuple(sorted(X+(i,))),S):val for (X,S),val in v.items()}
                 for i in range(f)])==f
    linear,joint = [],[]
    for j in range(k):
        for i in range(f):
            low = {(tuple(sorted(X+(i,))),S):val for (X,S),val in wedge(u,j).items()}
            high = {(tuple(sorted(X+(i,))),S):val for (X,S),val in wedge(v,j).items()}
            linear.append(low)
            joint.append({**low,**high})
    assert rank(linear)==k*f-int(k==4 and h==3)
    assert rank(joint)==k*f
    return len(joint)


def mixed(f,j,w):
    # At the chosen frames all matrices are polynomials. Use additional
    # distinct pure monomials for the remaining frame vectors.
    u = [{(0,1):1}]+[{(i,i):1} for i in range(j-1)]
    v = [{(i,)*4:1 for i in range(f)}]+[{(0,0,0,i):1} for i in range(1,w)]
    assert rank(u)==j and rank(v)==w
    rows = []
    for r in range(j):
        for i in range(f):
            out = Counter()
            for s,V in enumerate(v):
                for X,val in V.items():
                    if i in X:
                        Y = list(X)
                        Y.remove(i)
                        out[r,s,tuple(Y)] += X.count(i)*val
            rows.append(out)
    for s in range(w):
        for i in range(f):
            rows.append({(r,s,tuple(sorted((i,)+X))):val
                         for r,U in enumerate(u) for X,val in U.items()})
    assert rank(rows)==f*(j+w)
    return len(rows)


if __name__ == "__main__":
    for f in range(2,7):
        assert endpoints(f,4,4)==4*f
    print("last contraction ranks in the invariant construction 8 12 16 20 24")
    for f in (5,6,7):
        vals = [endpoints(f,k,h) for k in range(4,11)
                for h in (k-1,k) if h<k or not k%2]
        print("f",f,"joint sectors",len(vals),"ranks",min(vals),"to",max(vals))
    vals = [mixed(f,j,w) for f in range(4,11) for j in range(3,f) for w in (1,2,4)]
    print("mixed frame tests",len(vals),"ranks",min(vals),"to",max(vals))
