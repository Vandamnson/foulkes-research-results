"""Exact derivatives of the two singleton sums in tilted count coordinates."""
from fractions import Fraction as Q
from itertools import product
from functools import cache
from math import prod

assert __debug__


@cache
def levels(x,F):
    # Total weight and raw axis moments up through a scalar degree cap.
    n=len(x)
    table=[[1]+[0]*n for i in range(F+1)]
    for i,b in enumerate(x):
        for j in range(1,F+1):
            row=table[j-1]
            for k in range(n+1):
                table[j][k]+=b*row[k]
            table[j][i+1]+=b*row[0]
    return tuple(table[-1])


def check(x,v,F):
    m=len(v)
    best=[int(b>0) for b in v]
    y=[Q(2)**b for b in v]
    # w0=0, all other subset fugacities are at most one.
    z=Q(1,prod(y[i] for i in range(m) if best[i]))
    A=z*prod(1+t for t in y)
    full=A*prod(1/(1-t) for t in x)
    # First compute the tilted moments directly by comparing each bit
    # with the maximizing subset. Signs are taken in the increasing direction.
    total=0
    col=[0]*m
    scalar=[0]*len(x)
    for bits in product((0,1),repeat=m):
        u=prod(Q(2)**(-abs(v[i])) for i in range(m) if bits[i]!=best[i])
        S,*mom=levels(x,F-sum(bits))
        total+=u*S
        for i,t in enumerate(mom):
            scalar[i]+=u*t
        for i,b in enumerate(bits):
            col[i]+=u*S*abs(b-best[i])
    assert total<=full
    # Recompute the unshifted derivatives by the elementary recurrence
    # after singling out the bit. Subtract the changed count derivative.
    for i in range(m):
        e=[1]+[0]*(m-1)
        for j,b in enumerate(y):
            if i!=j:
                for r in range(m-1,0,-1):
                    e[r]+=b*e[r-1]
        raw=z*y[i]*sum(c*levels(x,F-j-1)[0] for j,c in enumerate(e))
        assert abs(raw-best[i]*total)==col[i]
        assert 0<col[i]<=full/(1+2**abs(v[i]))
    # Repeatedly remove one unit on the differentiated scalar axis.
    e=[1]+[0]*m
    for b in y:
        for i in range(m,0,-1):
            e[i]+=b*e[i-1]
    for i,t in enumerate(x):
        h=[levels(x,depth)[0] for depth in range(F+1)]
        axis=[0]
        for depth in range(F):
            axis.append(t*(axis[-1]+h[depth]))
        assert z*sum(c*axis[F-j] for j,c in enumerate(e))==scalar[i]
        assert 0<scalar[i]<=full*t/(1-t)
    return m,len(x)


def main():
    sums=cols=axes=0
    for m in (0,1,2,4,6,9):
        for pattern in (0,1,2):
            v=tuple((1 if (i+pattern)%3 else -1)*((i+pattern)%4)**2 for i in range(m))
            for prices in ((1,2),(1,2,20),(1,3,6,24)):
                for delta in (-1,1):
                    n,t=check(tuple(Q(1,2**b) for b in prices),v,m+6+delta)
                    sums+=1
                    cols+=n
                    axes+=t
        print("columns",m,"two caps, three scalar lists, three patterns")
    print("singleton sums",sums)
    print("tilted column derivatives and bounds",cols)
    print("scalar derivatives and bounds",axes)


if __name__=="__main__":
    main()
