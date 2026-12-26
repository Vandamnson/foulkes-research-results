"""Row action, Gram Jacobian, exterior shifts and exact labels."""
from collections import Counter
from itertools import combinations, combinations_with_replacement as multi
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank

pairs = list(combinations(range(4),2))


def pairing(x,y):
    if set(x)&set(y):
        return 0
    return (-1)**sum(i>j for i in x for j in y)


def action(i,j):
    a = Counter()
    for Q in pairs:
        if j in Q:
            w = [i if s==j else s for s in Q]
            if w[0]!=w[1]:
                a[tuple(sorted(w)),Q] = 1 if w[0]<w[1] else -1
    return a


def symmetry():
    alg = [action(i,j) for i in range(4) for j in range(4) if i!=j]
    for i in range(3):
        a = action(i,i)
        a.subtract(action(3,3))
        alg.append(a)
    assert rank(alg)==15
    for a in alg:
        for x in pairs:
            for y in pairs:
                assert sum(a[z,x]*pairing(z,y)+a[z,y]*pairing(x,z) for z in pairs)==0
    for f in range(2,7):
        # Kernel at the first f coordinate bivectors.
        mats = [{(x,y):a[x,y] for x in pairs for y in pairs[:f]} for a in alg]
        assert 15-rank(mats)==comb(6-f,2)
    print("traceless action rank 15, stabilizer dimensions 6 3 1 0 0")


def jacobian(f):
    # Differentiate all Gram entries at the first f coordinate bivectors.
    rows = []
    for i,j in multi(range(f),2):
        d = Counter()
        for p in pairs:
            d[i,p] += pairing(p,pairs[j])
            d[j,p] += pairing(pairs[i],p)
        rows.append(d)
    return rank(rows)


def characters(f):
    B = comb(f+1,2)
    Q = 4+4*B
    xi = 1+3*B-f
    core,row = [0]*f,[1]*4
    for S in combinations(range(4),3):
        for w in multi(range(f),2):
            for i in w:
                core[i] += 1
            for j in S:
                row[j] += 1
    for i in range(f):
        for j in range(4):
            core[i] -= 1
            row[j] -= 1
    assert core==[4*f]*f and row==[xi]*4
    assert 4*xi-Q==4*f*f
    gain = B+comb(f+2,3)-2-(f*f-1)-(comb(f,2)-1)
    assert gain==[2,4,8,15,26][f-2]
    for a in range(151,451,2):
        b = a+1
        for x in range(a//2+1,a-f+2):
            r2,r3 = b-x-Q+xi,2*x-b+Q-2*xi
            assert r2+r3+xi==x and 2*r2+r3+Q==b
            assert 2*r2+3*r3+4*f*f==4*x-b
    print("f",f,"Gram rank",jacobian(f),"sites",Q,"row shift",xi,"gain",gain)


if __name__ == "__main__":
    symmetry()
    for f in range(2,7):
        assert jacobian(f)==comb(f+1,2)
        characters(f)
