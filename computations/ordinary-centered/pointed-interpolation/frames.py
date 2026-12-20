"""Compute the squarefree projection on a bounded simultaneous kernel."""
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"gradient-lift"))
from three import rank
assert __debug__


def words(total,m,cap):
    if m==0:
        if not total:
            yield ()
        return
    for j in range(max(0,total-(m-1)*cap),min(cap,total)+1):
        for w in words(total-j,m-1,cap):
            yield (j,)+w


def check(k,q):
    deriv = []
    both = []
    for t in words(k,k+1,q+1):
        v = {t[:i]+(x-1,)+t[i+1:]:x for i,x in enumerate(t) if x}
        deriv.append(v)
        both.append({**v,**({t:1} if max(t)==1 else {})})
    dim = rank(deriv)
    image = rank(both)-dim
    assert image==k+1-int(q==1 and k%2==1)
    print("k",k,"q",q,"domain",len(both),"translation kernel",len(both)-dim,
          "squarefree rank",image,flush=True)


if __name__=="__main__":
    for k in range(2,7):
        for q in range(1,4):
            check(k,q)
