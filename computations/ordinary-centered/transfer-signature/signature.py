"""Independent two-site expansion and exact signs on both subspaces."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import comb, factorial, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "exterior-transfer"))
from reverse import powers, add, sub, weight, factor, inverse, insert

assert __debug__


@cache
def norm(v):
    return prod(map(factorial,v))


@cache
def pair(u,v,t):
    # Elements u,v are degree d on both sides. Multiply the first by x,
    # apply the inverse from the preceding note, differentiate by x there.
    h,d=len(u),sum(u)
    a=d+1
    x=(1,)+(0,)*(h-1)
    scale=factor(a)
    direct={(sub(p,x),q):p[0]*c for (p,q),c in inverse(add(u,x),v).items()
            if p[0] and d-q[0]<=t and a-p[0]<=t}
    if sum(u[1:])+sum(v[1:])>d:
        return direct  # The triangular formula is only used at pair total <= d.
    # Independent triangular solve. A step of -Z replaces one letter in the
    # first slot by x and an x in the second slot by that letter.
    step={(v,u):scale}
    out=Counter()
    while step:
        out.update(step)
        tmp=Counter()
        for (p,q),c in step.items():
            if d-q[0]==t:
                continue
            for j,e in enumerate(x):
                if j and p[j]:
                    move=list(x)
                    move[j]=-1
                    value,r=divmod(-c*p[j],p[0]+1)
                    assert not r
                    tmp[add(p,move),sub(q,move)]+=value
        step=tmp
    assert dict(out)==direct
    return direct


def restricted(M,basis,sign):
    # Every column is a list (index, coefficient) in the common-degree basis.
    return [[sign*sum(c*d*M[i][j] for i,c in u for j,d in v)
             for v in basis] for u in basis]


def definite(M):
    # Fraction-free Sylvester criterion. Check the pivots in their given order.
    size=len(M)
    previous=1
    for k in range(size):
        pivot=M[k][k]
        if pivot<=0:
            return False
        for i in range(k+1,size):
            for j in range(i,size):
                z,r=divmod(pivot*M[i][j]-M[i][k]*M[k][j],previous)
                assert not r
                M[i][j]=M[j][i]=z
        previous=pivot
    return True


def block(a,t,items):
    n=len(items)
    idx={z:i for i,z in enumerate(items)}
    M=[[0]*n for _ in items]
    norms=[norm(u)*prod(map(norm,L)) for u,L in items]  # omit a! from the wedge
    plus,minus=[],[]
    for j,(u,L) in enumerate(items):
        M[j][j]+=(1+u[0])*factor(a)*norms[j]
        for k,v in enumerate(L):
            for (p,q),c in pair(u,v,t).items():
                s,N=insert(q,L[:k]+L[k+1:])
                if s:
                    i=idx[p,N]
                    M[i][j]+=(-1)**k*s*c*norms[i]
        if u in L:
            plus.append([(j,1)])
        elif u<L[0]:
            full=(u,)+L
            col=[(idx[w,full[:k]+full[k+1:]],(-1)**k) for k,w in enumerate(full)]
            assert all(norms[i]==norms[j] for i,c in col)
            minus.append(col)
            plus.extend([[(j,1),(i,-c)] for i,c in col[1:]])
    assert len(plus)+len(minus)==n
    assert all(M[i][j]==M[j][i] for i in range(n) for j in range(n))
    return (len(plus),len(minus),definite(restricted(M,plus,1)),
            definite(restricted(M,minus,-1)))


def audit(a,h,t,inside=True):
    B=tuple(z for z in powers(h,a-1) if sum(z[1:])<=t)
    groups=defaultdict(list)
    for L in combinations(B,a):
        w=weight(L)
        for u in B:
            groups[add(u,w)].append((u,L))
    pos=neg=badpos=badneg=0
    for items in groups.values():
        p,m,goodp,goodm=block(a,t,items)
        pos+=p
        neg+=m
        badpos+=int(not goodp)
        badneg+=int(not goodm)
    assert neg==comb(len(B),a+1) and pos+neg==len(B)*comb(len(B),a)
    print("a h t =",a,h,t,"basis",len(B),"weights",len(groups),
          "dimensions (+,-)",pos,neg,"failed sign tests",badpos,badneg)
    if inside:
        assert 3*t<=a and not badpos and not badneg
    else:
        assert 3*t>a and badpos+badneg


if __name__=="__main__":
    for params in [(3,4,1),(4,5,1),(6,4,2),(7,4,2),(8,4,2),(9,3,3)]:
        audit(*params)
    print("Outside the theorem")
    audit(3,3,2,False)
    print("Pair expansions agree through pair total a-1. All tests used integer arithmetic.")
