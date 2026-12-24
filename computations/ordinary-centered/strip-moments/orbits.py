"""Permute only after grouping at the corrected point. All weights here are scaled integers."""
from itertools import product
from collections import Counter
from random import Random
assert __debug__


def groups(v,tol):
    g=[[0]]
    for j in range(1,len(v)):
        if v[j-1]-v[j]>=tol:
            g.append([])
        g[-1].append(j)
    return g


def test():
    rng=Random(17219)
    cnt=Counter()
    unit=100000
    tol=6
    for m in range(2,10):
        A=list(product((0,1),repeat=m))
        for _ in range(32):
            # Cross zero, cross the grouping threshold, and preserve order.
            v=sorted([rng.choice((-8,-1,0,0,2,7))*unit+rng.randrange(-15,16)
                      for j in range(m)],reverse=True)
            p=sorted([x+rng.randrange(-11,12) for x in v],reverse=True)
            l=groups(v,tol)
            g=groups(p,tol)
            assert max(abs(x-y) for x,y in zip(p,v))<=11
            cnt["different groups"]+=l!=g
            for j in range(1,m):
                cnt["earlier gap closed"]+=v[j-1]-v[j]>=tol and p[j-1]==p[j]
                cnt["gap now below threshold"]+=v[j-1]-v[j]>=tol>p[j-1]-p[j]
            for c in (0,1):
                w={a:sum(x*b for x,b in zip(v,a)) for a in A}
                sym=[a for a in A if (c+sum(a))%2==0]
                z=-max(w[a] for a in sym)-rng.randrange(1,unit//2)
                W=max(0,z+max(w.values()))
                orbit={}
                for a in sym:
                    key=tuple(sum(a[j] for j in part) for part in g)
                    orbit.setdefault(key,[]).append(a)
                for o in orbit.values():
                    s=max(o,key=w.get)
                    if z+w[s]<-unit:
                        continue
                    for a in o:
                        assert z+w[a]>=-3*unit
                        assert all(abs(v[j])<=W+2*unit for j in range(m) if a[j]!=s[j])
                        cnt["orbit members"]+=1
                        cnt["different members"]+=a!=s
                        cnt["positive maximum"]+=W>0
                        cnt["sign-changing group"]+=any(min(v[j] for j in r)<=0<max(v[j] for j in r) for r in g)
    for k,v in cnt.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    test()
