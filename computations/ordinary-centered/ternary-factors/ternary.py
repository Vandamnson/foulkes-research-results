"""Finite tests of the ternary argument. No imported project code."""
from math import comb
from itertools import combinations
from random import Random

P = 1000003


def rank(columns):
    basis = {}
    for col in columns:
        col = {k:v%P for k,v in col.items() if v%P}
        while col:
            k = max(col)
            if k not in basis:
                inv = pow(col[k],-1,P)
                basis[k] = {i:c*inv%P for i,c in col.items()}
                break
            c = col[k]
            for i,t in basis[k].items():
                val = (col.get(i,0)-c*t)%P
                if val: col[i] = val
                else: col.pop(i,None)
    return len(basis)


def mixed(L,j):
    # Multiply a binary form of degree j by (Y-X)^L in the two truncations.
    cols = [{k+i:(-1)**k*comb(L,k) for k in range(L+1)
             if j<k+i<L} for i in range(j+1)]
    assert rank(cols)==min(j+1,L-j-1)


def lines(h):
    # Values and derivatives along the x direction on parallel lines.
    degree=2*h
    points=[(x,y) for y in range(degree+1)
            for x in range((degree-y+2)//2)]
    assert len(points)==(h+1)**2
    def columns():
        for i in range(degree+1):
            for j in range(degree-i+1):
                yield {(x,y,t):(i if t else 1)*x**(i-t)*y**j
                       for x,y in points for t in range(min(i,1)+1)}
    r=rank(columns())
    assert r==comb(degree+2,2)
    return r


def omitted(p):
    # Products of all but two vectors, tested at all pair annihilators.
    roots=[(1,j,j*j) for j in range(p)]
    columns=[]
    for pair in combinations(range(p),2):
        values={}
        for i,j in combinations(range(p),2):
            v=1
            for k,(x,y,z) in enumerate(roots):
                if k not in pair:
                    v=v*(i*j*x-(i+j)*y+z)%P
            if v:
                values[i,j]=v
        assert set(values)=={pair}
        columns.append(values)
    assert rank(columns)==comb(p,2)


def endpoint(a,b,n):
    rstar=4 if n==3 else n+2
    for i in range(1,a-rstar+1):
        r = a-i
        p = b-a+n+i
        c = b-p+2
        h = r-c
        assert p-2>h==n-2 and c>=2
        assert r>=3*h+1 or (c>=4 and p-2>=(h+1)**2)
    assert n==3 or b>=(min(a,rstar)-1)**2-3
    return max(a-rstar,0)


def direct(a,b,wt):
    # Actual products of b-a+3 factors with an unrestricted cofactor.
    # On the dominant input weight, evaluate every coefficient monomial.
    assert sum(wt)==a*b
    def mons(d):
        return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
    def patterns(res,slots,start):
        if slots==1:
            if res>=start: yield (res,)
            return
        for v in alphabet:
            if v<start:continue
            rem=tuple(t-u for t,u in zip(res,v))
            if min(rem)<0 or v[0]*(slots-1)>rem[0]:continue
            for rest in patterns(rem,slots-1,v):
                yield (v,)+rest
    alphabet=mons(b)
    cols=list(patterns(wt,a,(0,0,0)))
    rng=Random(831728)
    def rows():
        for _ in range(len(cols)+7):
            g={v:rng.randrange(P) for v in mons(a-3)}
            for __ in range(b-a+3):
                res={}
                linear=[rng.randrange(P) for i in range(3)]
                for v,c in g.items():
                    for i in range(3):
                        w=list(v)
                        w[i]+=1
                        w=tuple(w)
                        res[w]=(res.get(w,0)+c*linear[i])%P
                g=res
            data={}
            for j,m in enumerate(cols):
                z=1
                for v in m:z=z*g[v]%P
                data[j]=z
            yield data
    r=rank(rows())
    assert r==len(cols)>0
    print("factored forms",a,b,"weight",wt,"full rank",r)


if __name__=="__main__":
    count=0
    for L in range(2,35):
        for j in range(L):
            mixed(L,j)
            count+=1
    print("truncated binary ranks",count)
    print("directional interpolation ranks",[lines(h) for h in range(1,10)])
    for p in range(3,23):
        omitted(p)
    print("omitted pairs verified, p = 3 through 22")
    steps=0
    for n in range(3,45):
        B=3 if n==3 else (n+1)**2-3
        for b in (B,B+1,B+31):
            for a in sorted(set((n,min(b,n+2),min(b,n+3),b))):
                steps+=endpoint(a,b,n)
    print("freeing steps",steps)
    for case in [(4,4,(6,5,5)),(5,5,(14,7,4)),(5,6,(20,6,4)),
                 (6,6,(26,5,5)),(7,8,(47,5,4))]:
        direct(*case)
