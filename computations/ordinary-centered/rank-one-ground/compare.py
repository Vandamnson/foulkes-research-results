"""Compare both kernel formulas with unrelated coefficient calculations."""
from pathlib import Path
from collections import Counter
import sys
from first_order import source
from residual import spaces
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"binary-stability"))
from orbits import direct,mixed,partitions
assert __debug__


def predicted(d,c,s,t):
    n = c-3+d
    e = 2+sum(s)-sum(t)
    g = c-e
    gap = g-max(s,default=0)
    slack = c-3-len(s)-len(t)
    assert c>=6 and 0<=e and g>=3 and min(gap,slack)>=0
    rho = (c,)*(d-1)+(g,)+s
    actual = mixed(n,d,1,rho,t)
    smaller = (c-2,)*(d-1)+(g-2,)+s
    old = defect = 0
    kind = 'none'
    if gap>=2 and slack>=2:
        old = mixed(n-2,d,1,smaller,t)
        kind = 'interior'
    if gap>=2 and slack==0:
        # The signed characteristic with two too many rows.
        if smaller[-1]==t[-1]==1:
            defect = mixed(n-2,d,1,smaller[:-1],t[:-1])
            kind = 'height'
        assert mixed(n-2,d,1,smaller,t)==-defect
    if gap==0 and slack>=2:
        mu = (c-2,)*(d-1)+(g-1,g-1)+s[1:]
        if tuple(sorted(mu,reverse=True))==mu:
            defect = mixed(n-2,d,1,mu,t)
            kind = 'tie'
    return actual,old,defect,kind


def examine(c,s,t,original=False):
    e = 2+sum(s)-sum(t)
    result = [predicted(d,c,s,t) for d in (1,2)]
    if original:
        lam = tuple(c+i for i in t)+(c,)*(c-3-len(s)-len(t))+tuple(c-i for i in reversed(s))+(e,)
        lam = tuple(i for i in lam if i)
        for d in (1,2):
            assert result[d-1][0]==direct(c-3+d,c-d,lam)
    k1 = source(s,t,c)
    m,n,k2,linear = spaces(s,t,c,True)
    for k,(actual,old,defect,kind) in zip((k1,k2),result):
        assert actual==old+k-defect,(c,s,t,k,result,m,n,linear)
    return result,(k1,k2,m,n,linear)


def scan():
    totals = Counter()
    examples = set()
    for c in (6,8,10):
        for h in range(6 if c==6 else 5):
            for s in partitions(h,2):
                for e in range(3):
                    for t in partitions(h+2-e,2):
                        if e+max(s,default=0)>c or len(s+t)>c-3:
                            continue
                        if sum(s+t)>7 and (len(s+t)>2 or sum(s+t)>9):
                            continue
                        original = c==6
                        pair,(k1,k2,m,n,l) = examine(c,s,t,original)
                        totals["pairs"] += 1
                        totals["direct pairs"] += original
                        totals["changed by nonlinear terms"] += l!=k2
                        totals["below full rank"] += k2>max(0,m-n)
                        for d,(v,old,defect,kind) in enumerate(pair,1):
                            totals[kind] += 1
                            if defect:
                                totals["positive "+kind+" defect"] += 1
                                if (d,kind) not in examples:
                                    examples.add((d,kind))
                                    print("positive",kind,"defect",d,c,s,t,v,old,defect,flush=True)
                        if all(row[3]=="interior" for row in pair):
                            totals["ordinary steps"] += 1
                            totals["source step positive"] += k1>0
                            totals["source step larger"] += k1>k2
    print("Direct kernels and mixed checks",dict(totals),flush=True)
    for c,s,t in [(8,(5,),(4,)),(10,(5,),(2,))]:
        pair,dims = examine(c,s,t)
        assert all(kind=="tie" and defc>0 for _,_,defc,kind in pair)
        print("Tie at",c,s,t,"values, old, correction, type",pair,"kernel dimensions",dims[:2])
    print("For sigma=(3), theta=(5), c, source, target, increments")
    for c in range(6,19,2):
        pair,dims = examine(c,(3,),(5,))
        print(c,pair[0][0],pair[1][0],*dims[:2])


if __name__=="__main__":
    scan()
