"""Test (5) with one E letter and two V letters, including the V raising equation."""
from collections import Counter
from itertools import product
from math import comb
from cost import D,F,matrix
from recovery import profiles,add
assert __debug__


def inputs(b,p,ds,cap,e_total,y_total):
    # A donor is recorded by (number of E letters, number of V-y letters).
    # The remaining letters are V-x. Only the p marks have orbit symmetry.
    for marks in profiles(p,e_total):
        if max(marks)>cap:
            continue
        e=marks+(0,)*len(ds)
        for y in profiles(len(e),y_total):
            P=tuple(zip(e,y))
            if P[:p]!=tuple(sorted(P[:p])):
                continue
            if all(i+j<=d for (i,j),d in zip(P,(b,)*p+ds)):
                yield P


def raising(P,p):
    out=Counter()
    for i,(e,y) in enumerate(P):
        if y:
            R=P[:i]+((e,y-1),)+P[i+1:]
            out[0,tuple(sorted(R[:p])),R[p:]]+=y
    return out


def transfer(P,p,g,degrees):
    # Send one letter per donor to each receiver, then orbit-average inside.
    states={((),((0,0),)*g):1}
    for (e,y),d in zip(P,degrees):
        more=Counter()
        for sent in product(range(3),repeat=g):
            left=[d-e-y,e,y]
            weight=1
            for color in sent:
                weight*=left[color]
                left[color]-=1
            if not weight:
                continue
            for (old,new),value in states.items():
                R=tuple((u+(c==1),v+(c==2)) for (u,v),c in zip(new,sent))
                more[old+(tuple(left[1:]),),R]+=value*weight
        states=more
    out=Counter()
    for (old,new),value in states.items():
        out[1,tuple(sorted(old[:p]+new)),old[p:]]+=value
    return out


def check(p,g,ds,cap):
    a=p+len(ds)
    b=a+g
    d=min(b-cap,min(ds))
    q=g+D(p,g)
    k=d//q
    assert matrix(a,g,p) and 0<k<=a
    bound=k*(d+1)-q*comb(k+1,2)
    blocks=cols=highest=beyond=0
    for e in range(1,min(F(p,g),p*cap)+1):
        for y in range(bound):
            keys=list(inputs(b,p,ds,cap,e,y))
            assert keys and len(keys)==len(set(keys))
            high,combined={},{}
            for P in keys:
                E=raising(P,p)
                add(E,high)
                E.update(transfer(P,p,g,(b,)*p+ds))
                assert add(E,combined)
            assert len(combined)==len(keys)
            blocks+=1
            cols+=len(keys)
            highest+=len(keys)-len(high)
            if y>=d+1-q:
                beyond+=len(keys)-len(high)
    print("a p g cap outside d q k threshold",a,p,g,cap,ds,d,q,k,bound)
    print("blocks columns highest beyond_k1",blocks,cols,highest,beyond)
    return blocks,cols,highest,beyond


if __name__=="__main__":
    cases=((1,1,(6,6,6,7,7),1),(1,2,(5,6,6,6),1),
           (2,1,(8,)*6,2),(2,2,(9,)*7,2),(3,1,(11,)*8,1))
    values=[check(*c) for c in cases]
    print("totals",*(sum(v) for v in zip(*values)))
    assert sum(r[3] for r in values)>0
