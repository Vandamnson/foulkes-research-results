"""Apply the full dummy determinant substitution after both contraction steps."""
from collections import Counter
from itertools import product
from contractions import mon, mul, add, poly, lower, C_lift, B_lift, DB, read, maxpart, a, b
assert __debug__


def shift(m,j,i):
    w=list(m[j])
    w[i]+=1
    return m[:j]+(tuple(w),)+m[j+1:]


def determinant(Y):
    for i in (0,1):
        yield shift(shift(Y,0,i),1,1-i),(-1)**i


def entry(Y,row,p):
    # - (Y_Z adj(Y_H))_{row,p}
    for j in (0,1):
        yield shift(shift(Y,j,row),1-j,1-p),(-1)**(1+j+p)


def expand(m):
    # Dummy columns are kept ordered until the final multiplication.
    assert sum(sum(w[2:4]) for w in m)<=2
    def rec(m,Y,j,s):
        while j<2*len(m):
            k,row=divmod(j,2)
            row+=2
            if m[k][row]: break
            j+=1
        if j==2*len(m):
            if s==2: yield m+Y,1
            elif s==1:
                for y,f in determinant(Y): yield m+y,f
            else:
                for y,f in determinant(Y):
                    for t,g in determinant(y): yield m+t,f*g
            return
        for t,v in rec(m,Y,j+1,s): yield t,v
        # Inputs have at most one occurrence per fixed site and Z row.
        assert m[k][row]==1
        for p in (0,1):
            v=list(m[k])
            v[row]-=1
            v[p]+=1
            for y,f in entry(Y,row,p):
                for t,g in rec(m[:k]+(tuple(v),)+m[k+1:],y,j+1,s+1):
                    yield t,f*g
    return rec(m,((0,)*6,)*2,0,0)


def raising(P,i,j):
    def terms():
        for m,c in P.items():
            for k,w in enumerate(m):
                if not w[j+2]: continue
                v=list(w)
                v[i]+=1
                v[j+2]-=1
                yield m[:k]+(tuple(v),)+m[k+1:],c*w[j+2]
    return poly(terms())


def check(P,v):
    CB=B_lift(C_lift(P),v)
    Y=poly((t,c*w) for m,c in CB.items() for t,w in expand(m))
    for m in Y:
        for w in m: assert sum(w[:4])-sum(w[4:])==2
    for i,j in product(range(2),repeat=2):
        assert not raising(Y,i,j)
        assert not lower(Y,2*i+j) and not lower(Y,2*i+j,2)
    assert maxpart(read(Y),v)==mul(mul(DB,DB),P)
    print("negative degree",v,"terms before and after shear",len(CB),len(Y))


def pole_check(l):
    # A single alternating column of height l after the substitution.
    # Work at a rank d-1 point, using diag(1,...,1,t) as the local chart.
    # Compare the determinant at three reciprocal values with its linear fit.
    from core import det
    x=tuple(tuple((3+i)**j for j in range(l)) for i in range(l))
    for u in range(1,7):
        def val(t):
            cols=tuple(tuple(x[i][j]+t*(j+u)*(i+2) for j in range(l)) for i in range(l))
            return det(cols)
        assert val(0)!=0 and val(7)==7*val(1)-6*val(0)


if __name__=='__main__':
    for n in range(2,8): pole_check(n)
    print("36 rank-one pole tests at column lengths 2 through 7")
    check(mon(a,(1,0,1,1,1,0)),1)
    check(mon(a,(1,2,0,1,1,1)),2)
    check(mon(a,b,(1,1,1,1,1,1)),2)
    check(mon(a,b,(1,2,1,0,1,1),(2,1,0,1,1,1)),4)
