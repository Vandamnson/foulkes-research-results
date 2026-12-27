"""Test the dual lowering construction for a whole core coefficient module."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from pathlib import Path
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'even-quarter'))
from equations import act,B,C,second,poly,mul,add
from contractions import pair
assert __debug__


def mon(*entries):
    return {tuple(sorted(entries)):1}


def scale(p,c):
    return {m:c*x for m,x in p.items() if c*x}


def shear(P,i,j):
    return act(P,(j,),(i,))


def orbit():
    U=(2,0,0,0,0)
    V=(0,2,0,0,0)
    W=(1,1,0,0,0)
    D=add(mon(U,V),scale(mon(W,W),-1))
    base=mul(D,D)
    vectors={}
    for i in range(5):
        for j in range(5-i):
            p=base
            for _ in range(i): p=shear(p,2,0)
            for _ in range(j): p=shear(p,2,1)
            assert p
            vectors[i,j]=p
    return vectors


V=orbit()
assert len(V)==15
zero=(0,0)
Z=(0,0,0)


@cache
def solve(j):
    blocks=defaultdict(dict)
    for a in product(range(j+1),repeat=3):
        if sum(a)!=j: continue
        for t,v in V.items():
            f=v
            for i,k in enumerate(a):
                for _ in range(k): f=act(f,(),(i,4))
            weight=tuple(map(sum,zip(*next(iter(f)))))
            blocks[weight][a,t]=f
    result={}
    for block in blocks.values():
        rows=list(block.values())
        n=len(rows)
        gram=[[pair(p,q) for p in rows] for q in rows]
        for h in range(n):
            c=gram[h][h]
            assert c>0
            gram[h]=[x/c for x in gram[h]]
            rows[h]=scale(rows[h],1/c)
            for i in range(n):
                if i==h: continue
                z=gram[i][h]
                gram[i]=[x-z*y for x,y in zip(gram[i],gram[h])]
                rows[i]=add(rows[i],scale(rows[h],-z))
        for key,row in zip(block,rows):
            a,t=key
            result[key]=scale(row,pair(V[t],V[t]))
            for (b,s),q in block.items():
                assert pair(result[key],q)==int(a==b)*pair(V[t],V[s])
    print("order",j,"basis size",len(result),"largest weight block",max(map(len,blocks.values())))
    return result


def J(a): return solve(sum(a))[a,zero]


if __name__=="__main__":
    count=0
    for j in range(3):
        for (a,t),f in solve(j).items():
            for i in range(3):
                b=tuple(z-(i==k) for k,z in enumerate(a))
                assert B(f,i)==(solve(j-1)[b,t] if a[i] else {})
                count+=1
    print("dual lowering relations",count)
    # One pencil minor. The subalgebra uses u,v,w,z,xi in this order.
    # Its w to u raising is zero, while w to v need not vanish.
    u=(2,0,0,0,0)
    w=(1,0,1,0,0)
    a=(1,0,1,1,1)
    b=(2,0,0,1,1)
    f=add(mon(u,a),scale(mon(w,b),-1))
    for j in (1,2):
        if j==2: f=mul(f,f)
        g=second(f,J)
        assert not C(f) and not shear(f,0,2)
        assert all(not B(g,i) for i in range(3)) and not C(g)
        assert not shear(g,0,2)
        assert shear(g,1,2)==second(shear(f,1,2),J)
        surviving={m:v for m,v in g.items() if all(
            (x[4] or not x[2]+x[3]) and (x[2]+x[3],x[4])!=(1,1) for x in m)}
        assert surviving==mul(V[zero],mon(*([u,a]*j)))
        print("pencil minor power",j,"terms",len(g),"recovered",len(surviving))
