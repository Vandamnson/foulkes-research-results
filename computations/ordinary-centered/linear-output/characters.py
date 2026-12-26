"""Newton identities in the Schur basis for examples satisfying the theorem."""
from functools import lru_cache
from math import comb
from pathlib import Path
from runpy import run_path
base = Path(__file__).resolve().parents[1]


def down(lam,j,d):
    # Alternant coefficient in multiplication by p_j[h_d].
    # The matching determinant has nested rows within each residue class.
    n = len(lam)
    u = tuple(x+n-i-1 for i,x in enumerate(lam))
    last = {}
    limits = []
    for z in reversed(u):
        limits.append((z-last.get(z%j,-1)-1)//j)
        last[z%j]=z
    limits.reverse()
    if sum(limits)<d: return
    def visit(i,left,seq,sg):
        if i==n:
            if left==0:
                mu = tuple(x-n+t+1 for t,x in enumerate(sorted(seq,reverse=True)))
                yield tuple(x for x in mu if x),sg
            return
        for r in range(max(0,left-sum(limits[i+1:])),min(limits[i],left)+1):
            w = u[i]-j*r
            yield from visit(i+1,left-r,seq+(w,),sg*(-1)**sum(a<w for a in seq))
    yield from visit(0,d,(),1)


@lru_cache(None)
def pleth(n,d,lam,odd):
    assert sum(lam)==n*d
    if n==0: return 1
    if len(lam)>n: return 0
    if not d: return int(not odd or n<=1)
    total = 0
    for j in range(1,n+1):
        sign=(-1)**((j-1)*odd)
        for mu,c in down(lam,j,d):
            total += sign*c*pleth(n-j,d,mu,odd)
    assert total>=0 and total%n==0
    return total//n


def comp(n,d,lam):
    # Complement on the n slots. Odd width changes the slot symmetry.
    p = lam[0]
    mu = tuple(p-v for v in reversed(lam+(0,)*(n-len(lam))) if v<p)
    return pleth(n,p-d,mu,p%2)


def check(b,parts,threshold,full):
    a=b-1
    lam=tuple(i for i in parts if i)
    assert len(parts)==a and sum(lam)==a*b
    if threshold:
        assert parts[-2]>=b and sum(i>b for i in parts)>=6
    vals=[]
    for n,d in ((a,b),(b,a)):
        v=comp(n,d,lam)
        if full: assert v==pleth(n,d,lam,0)
        vals.append(v)
    assert vals[0]<=vals[1]
    print("a b",a,b,"full and complement" if full else "complement",parts,"S T",*vals)
    return vals


if __name__=="__main__":
    direct=run_path(str(base/"marked-factors"/"comparison.py"))["ordinary"]
    for lam in ((10,10,10,0,0),(11,10,9,0,0),(14,8,4,4,0)):
        got=check(6,lam,False,True)
        assert got==[direct(n,d,tuple(x for x in lam if x)) for n,d in ((5,6),(6,5))]
    for b in (8,10,12,14,16):
        for j in range(2):
            v=b//2-1+j
            parts=(b+2,)*v+(b,)*(b-2-v)+(2-2*j,)
            got=check(b,parts,v>=6,True)
            assert got[0]==1
    check(8,(9,)*6+(2,),True,True)
    check(10,(12,)*4+(11,)*2+(10,)*2+(0,),True,True)
    for b,m,delta in [(14,1,0),(16,1,2),(16,2,0),(18,2,2)]:
        count=(b-delta+2)//2
        parts=(b+2,)*count+(b,)*(b-2-count-2//m)+(b-m,)*(2//m)+(delta,)
        assert parts[-2]==b-m and comb(m+2,m+1)+8<b-m-delta
        got=check(b,parts,False,True)
        if m==2: assert got[0]>0
