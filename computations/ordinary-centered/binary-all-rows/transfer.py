"""Nonzero higher differentials in exact small filtered complexes.

These are Koszul complexes of abstract two to four row complexes of modules.
They test the homological calculation, not identification with shear cochains.
"""
from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-syzygies"))
from relations import rank
assert __debug__


def example(n,cap):
    # f_0, b survive vertically. Columns of the zigzag are joined by
    # successive actions of z_1,...,z_n. At j=1,...,n-1, delta f_j=g_j.
    # Also include contractible pairs with high exponent actions on f_0.
    grades = {"f0":(0,n,0),"b":(n,1,n*(n+1)//2)}
    vert = {}
    acts = {}
    for i in range(1,n):
        a,g = "f"+str(i),"g"+str(i)
        w = i*(i+1)//2
        grades[a],grades[g] = (i,n-i,w),(i,n-i+1,w)
        vert[a] = g
        acts["f"+str(i-1),i] = g
    acts["f"+str(n-1),n] = "b"
    for i in range(n+1,cap+1):
        a,g = "p"+str(i),"e"+str(i)
        grades[a],grades[g] = (1,n-1,i),(1,n,i)
        vert[a] = g
        acts["f0",i] = g
    return grades,vert,acts


def check(n,c,lo,hi):
    grades,vert,acts = example(n,c)
    inv = {b:a for a,b in vert.items()}
    def degree(arg):
        a,r,I = arg
        m,v,w = grades[a]
        return m+r+len(I),v-len(I),w+sum(I)
    def d(arg):
        a,r,I = arg
        m,v,w = grades[a]
        if m+r==hi:
            return {}
        out = {}
        for p,i in enumerate(I):
            b = (a,1) if i==0 and r==0 else (acts.get((a,i)),r)
            if b[0]:
                out[b+(I[:p]+I[p+1:],)] = (-1)**(p+v)
        return out
    def total(arg):
        a,r,I = arg
        out = d(arg)
        if a in vert:
            out[vert[a],r,I] = 1
        return out
    def transfer(arg):
        out = Counter()
        queue = [(arg,1)]
        while queue:
            u,z = queue.pop()
            for (a,r,I),value in d(u).items():
                if a in inv:
                    queue.append(((inv[a],r,I),-z*value))
                elif a not in vert:
                    out[a,r,I] += z*value
        return {k:z for k,z in out.items() if z}

    def compute(op,reduced):
        dim = Counter()
        mat = defaultdict(list)
        high = 0
        for a,(m,v,w) in grades.items():
            if reduced and a not in ("f0","b"):
                continue
            for r in range(2):  # tensor with Q[z_0]/(z_0^2)
                if not lo<=m+r<=hi:
                    continue
                for j in range(c+2):
                    for I in combinations(range(c+1),j):
                        arg = a,r,I
                        s,ell,wt = degree(arg)
                        dim[s,ell,wt] += 1
                        col = op(arg)
                        if not col:
                            continue
                        sq = Counter()
                        for u,z in col.items():
                            assert degree(u)==(s,ell+1,wt)
                            if reduced and u[0]=="b" and a=="f0":
                                assert j-len(u[2])==n
                                high += 1
                            for x,k in op(u).items():
                                sq[x] += k*z
                        assert not any(sq.values())
                        mat[s,ell,wt].append(col)
        rk = {u:rank(cols) for u,cols in mat.items()}
        H = Counter()
        for (s,ell,wt),z in dim.items():
            h = z-rk.get((s,ell,wt),0)-rk.get((s,ell-1,wt),0)
            assert h>=0
            if h:
                H[s,ell,wt] = h
        return H,dim,rk,high
    A,_,_,_ = compute(total,False)
    B,E,rk,high = compute(transfer,True)
    assert A==B
    tail = Counter()
    for space,sign in ((B,1),(E,-1)):
        for (s,ell,w),z in space.items():
            if ell<0:
                tail[s,w] += sign*(-1)**(-ell-1)*z
    for (s,ell,w),z in rk.items():
        if ell==-1:
            tail[s,w] += z
    assert not any(tail.values())
    return A,high,sum(z for (s,ell,w),z in rk.items() if ell==-1)


def main():
    trials = growth = high = to_zero = increment = 0
    for n in (2,3,4):
        per_order = 0
        for lo in range(n+2):
            for hi in range(lo,n+2):
                old = None
                for c in range(n,n+4):
                    H,t,u = check(n,c,lo,hi)
                    trials += 1
                    high += t
                    per_order += t
                    to_zero += u
                    if old is not None:
                        expected = old.copy()
                        expected.update({(s+1,ell-1,w+c):z for (s,ell,w),z in old.items()})
                        assert H==expected
                        growth += 1
                        increment += sum(z for (s,ell,w),z in old.items() if ell>0)
                    old = H
        assert per_order
        print("order",n,"nonzero entries changing the shear degree",per_order)
    print("original versus transferred cohomology and signed tails",trials)
    print("sum of transferred ranks from -1 to zero",to_zero)
    print("cutoff recurrences for full cohomology",growth)
    print("increments into nonnegative degrees, summed dimensions",increment)


if __name__=="__main__":
    main()
