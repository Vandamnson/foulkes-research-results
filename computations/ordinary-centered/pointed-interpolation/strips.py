"""Apply the last-row estimate to the published order-five square list."""
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"cartan-relations"))
from weights import K, pieri, mult, schur
assert __debug__

if __name__=="__main__":
    all_pred = defaultdict(list)
    for mu in K:
        for lam,strip in pieri(mu,5):
            if lam[-1]:
                all_pred[lam].append(mu)
    keep = {}
    for lam,M in all_pred.items():
        r = lam[-1]//2 if lam[-1]<5 else 5
        keep[lam] = [mu for mu in M if lam[-1]-mu[-1]>=r]
    gone = sorted(lam for lam,M in keep.items() if not M)
    stats = len(keep),sum(map(len,all_pred.values())),sum(map(len,keep.values())),len(gone)
    assert stats==(184,339,307,6)
    print("five-row types, strips, retained, types excluded",stats,flush=True)
    zero = (0,)*5
    X = schur(6,5,{zero:1})
    Y = schur(5,6,{zero:1})
    for lam in gone:
        assert all_pred[lam]==[(12,6,3,2,2)]
        assert X[lam]==mult(6,5,lam,zero)
        assert Y[lam]==mult(5,6,lam,zero)
        assert X[lam]<=Y[lam]
        print(lam,"ordinary multiplicities",X[lam],Y[lam])
