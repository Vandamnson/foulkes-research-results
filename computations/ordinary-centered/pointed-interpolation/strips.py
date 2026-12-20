"""Compare two strip estimates on the published order-five square list."""
from collections import defaultdict
from itertools import combinations_with_replacement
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

    # Reconstruct the entire incidence list independently from partitions.
    # Interlacing is equivalent to a horizontal strip in the skew diagram.
    pairs = set()
    for rows in combinations_with_replacement(range(1,14),4):  # 2*lambda_2+3 <= 30
        first=30-sum(rows)
        if first<rows[-1]:
            continue
        lam=(first,)+rows[::-1]
        for mu in K:
            if all(lam[i]>=mu[i]>=lam[i+1] for i in range(4)) and lam[4]>=mu[4]:
                pairs.add((lam,mu))
    assert len(pairs)==stats[1]
    assert pairs=={(lam,mu) for lam,M in all_pred.items() for mu in M}
    binary={lam:[mu for mu in M if sum(mu[2:])<sum(lam[2:])]
            for lam,M in all_pred.items()}
    for lam,M in keep.items():
        if lam[-1]>=2:
            assert set(M)<=set(binary[lam])
        else:
            assert M==all_pred[lam]
    print("last row, types, strips, binary retained, last-row retained,",
          "excluded by binary, excluded by last-row")
    for label,expected in [("1",(82,157,130,157,4,0)),(">=2",(102,182,176,150,1,6))]:
        block=[lam for lam in all_pred if (lam[-1]==1)==(label=="1")]
        counts=(len(block),*(sum(len(rule[lam]) for lam in block)
                            for rule in (all_pred,binary,keep)),
                *(sum(not rule[lam] for lam in block) for rule in (binary,keep)))
        assert counts==expected
        print(label,counts)
    old_gone={lam for lam,M in binary.items() if not M}
    new_gone=set(gone)
    assert old_gone & new_gone == {(17,6,3,2,2)}
    print("excluded by both",sorted(old_gone & new_gone))
    print("excluded only by binary",sorted(old_gone-new_gone))
    print("excluded only by last-row",sorted(new_gone-old_gone))
    zero = (0,)*5
    X = schur(6,5,{zero:1})
    Y = schur(5,6,{zero:1})
    for lam in sorted(old_gone|new_gone):
        if lam in new_gone:
            assert all_pred[lam]==[(12,6,3,2,2)]
        assert X[lam]==mult(6,5,lam,zero)
        assert Y[lam]==mult(5,6,lam,zero)
        assert X[lam]<=Y[lam]
        print(lam,"ordinary multiplicities",X[lam],Y[lam])
