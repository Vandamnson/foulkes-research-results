"""Exact sections of the five preliminary systems and the last products."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank

I=range(4)
edges=list(combinations(I,2))
unit=[tuple(int(i==j) for j in I) for i in I]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def plus(x,y):
    return tuple(a+b for a,b in zip(x,y))


def scale(t,x):
    return tuple(t*a for a in x)


def wedge(x,y):
    return tuple(x[i]*y[j]-x[j]*y[i] for i,j in edges)


def contract(a,w):
    t=[0]*4
    for (i,j),v in zip(edges,w):
        t[j]+=a[i]*v
        t[i]-=a[j]*v
    return tuple(t)


def dual(a,b):
    # Rows in span(a) which pair as the identity with the columns b.
    p,q,r,s=(dot(x,y) for x in a for y in b)
    inv=Q(1,p*s-q*r)
    return [scale(inv,plus(scale(s,a[0]),scale(-q,a[1]))),
            scale(inv,plus(scale(-r,a[0]),scale(p,a[1])))]


def check(a,b):
    p,q,r,s=(dot(x,y) for x in a for y in b[:2])
    repro=p*dot(a[0],b[1])-dot(a[0],b[2])*dot(a[0],b[3])
    if not p*s*(p*s-q*r)*repro:
        return False
    ell=dual(a,b[:2])
    d=dual(b[:2],a)
    assert all(dot(a[i],d[j])==(i==j) for i in range(2) for j in range(2))
    # D_V and C_WU sections are tested on arbitrary row directions.
    for v in unit:
        w=[scale(-1,contract(t,wedge(v,m))) for t,m in zip(ell,b)]
        assert plus(w[0],scale(dot(ell[0],w[1]),b[0]))==v
        rx,ry=(wedge(v,t) for t in a)
        coeffs=[dot(v,u) for u in d]
        assert dot(rx,wedge(*d))==-coeffs[1]
        assert dot(ry,wedge(*d))==coeffs[0]
        for e in unit:
            k=plus(plus(e,scale(-dot(a[0],e),d[0])),scale(-dot(a[1],e),d[1]))
            assert dot(ry,wedge(d[1],k))==-dot(v,k)
    # Project to the hyperplane of free X entries, with a separate top copy.
    u=wedge(*a)
    v=wedge(*d)
    assert dot(u,v)==1
    rows=[]
    for t in range(6):
        rows.append({i:int(i==t)-v[t]*u[i] for i in range(6)})
    assert rank(rows)==5
    assert rank(rows+[{i:Q(u[i],p) for i in range(6)}])==6
    # Two squares followed by the two pure fourth powers in the last list.
    last=[]
    for i in range(2):
        source=[]
        for t in unit:
            row={j:x for j,x in enumerate(wedge(t,a[i]))}
            row[6]=dot(t,b[i])
            source.append(row)
            last.append({(i,j):x for j,x in row.items()})
        assert rank(source)==4
    assert rank(last)==8
    # Remaining preliminary matrices.
    assert rank([{0:4*p},{1:4*s}])==2
    assert rank([{0:p,1:dot(a[0],b[2])},{0:dot(a[0],b[3]),1:q}])==2
    assert rank([{0:p}])==1
    return True


if __name__=="__main__":
    rng=Random(314159)
    def vector():
        return tuple(rng.randint(-4,4) for i in I)
    n=0
    while n<120:
        n+=check([vector(),vector()],[vector() for i in I])
    print(n,"open points, all rational section identities")
    print("uncorrected and corrected ranks 5 6")
    print("preliminary ranks 4 2 2 4 1, source last rank 4, target last rank 8")
