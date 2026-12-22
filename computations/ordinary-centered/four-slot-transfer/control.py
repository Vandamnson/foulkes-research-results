"""Detector and symmetry controls using actual differentiated determinants."""
from functools import cache
from math import factorial,comb
from random import Random
assert __debug__

def determinant(A):
    rows=[list(r) for r in A]
    n=len(rows)
    old=1
    sign=1
    for i in range(n-1):
        if not rows[i][i]:
            j=next((j for j in range(i+1,n) if rows[j][i]),None)
            if j is None:
                return 0
            rows[i],rows[j]=rows[j],rows[i]
            sign=-sign
        c=rows[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                v=rows[j][k]*c-rows[i][k]*rows[j][i]
                assert v%old==0
                rows[j][k]=v//old
        old=c
    return sign*rows[-1][-1]

def permanent(A):
    @cache
    def step(cols):
        if not cols:
            return 1
        i=len(A)-len(cols)
        return sum(A[i][k]*step(cols[:j]+cols[j+1:])
                   for j,k in enumerate(cols) if A[i][k])
    return step(tuple(range(len(A))))

def detection(x,u,w,Y):
    d=len(Y)
    # Every determinant in the dth power has to supply exactly two
    # replacements, one by u and one by w. Compute all ordered choices.
    A=[[0 if i==j else determinant([x]+[
        u if k==i else w if k==j else y for k,y in enumerate(Y)])
        for j in range(d)] for i in range(d)]
    assert all(A[i][j]==-A[j][i] for i in range(d) for j in range(d))
    return factorial(d)*permanent(A)

def control(d):
    n=d+1
    points=[tuple(int(i==j) for j in range(n)) for i in range(n)]
    x,u,w=points[:3]
    rng=Random(d*83)
    rand=lambda:tuple(rng.randrange(-3,4) for j in range(n))
    assert determinant(points)**d==1
    assert determinant([u,x]+points[2:])**d==(-1)**d
    if d%2:
        for _ in range(4):
            assert detection(rand(),rand(),rand(),[rand() for j in range(d)])==0
        print('d',d,'alternating input, four zero coefficients')
        return
    half=d//2
    Y=[]
    for block in (points[3:half+2],points[half+2:]):
        assert len(block)==half-1
        Y.extend(block)
        Y.append(tuple(-sum(v[i] for v in block) for i in range(n)))
    answer=detection(x,u,w,Y)
    assert answer==(-1)**half*comb(d,half)*factorial(half)**4
    new_u=tuple(3*z+2*t for z,t in zip(u,w))
    assert detection(x,new_u,w,Y)==3**d*answer
    print('d',d,'symmetric input, two-factor coefficient',answer)

if __name__=='__main__':
    for d in range(2,13):
        control(d)
