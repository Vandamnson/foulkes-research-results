"""Compare direct determinant expansion in a square-zero ring with formula (4)."""
from itertools import permutations,combinations
from math import prod,perm
from random import Random
assert __debug__

def mul(A,B):
    out={}
    for i,c in A.items():
        for j,b in B.items():
            if not i&j:out[i|j]=out.get(i|j,0)+c*b
    return {i:c for i,c in out.items() if c}

def check(X,p):
    m=len(p)
    u=[sum(c*y for c,y in zip(row,p)) for row in X]
    Y=[[{0:x,1<<j:u[i]} for j,x in enumerate(row)] for i,row in enumerate(X)]
    det={}
    for order in permutations(range(m)):
        inv=sum(x>y for i,x in enumerate(order) for y in order[i+1:])
        H={0:(-1)**inv}
        for i,j in enumerate(order):H=mul(H,Y[i][j])
        for i,c in H.items():det[i]=det.get(i,0)+c
    assert det[0]
    F={0:1}
    for factor in Y[0]:F=mul(F,factor)
    z=[x*y for x,y in zip(p,X[0])]
    vals=[]
    for e in range(7):
        lhs=F.get((1<<m)-1,0)
        rhs=sum(perm(e,k)*u[0]**(m-k)*sum(prod(w) for w in combinations(z,k))
                for k in range(min(e,m)+1))
        assert lhs==det[0]**e*rhs
        vals.append(rhs)
        F=mul(F,det)
    return vals

if __name__=='__main__':
    rng=Random(126)
    for m in range(2,8):
        X=[[1]*m]+[[int(i==j) for j in range(m)] for i in range(1,m)]
        A=check(X,[2]+[0]*(m-1))
        B=check(X,[1,1]+[0]*(m-2))
        assert all(b-a==e*(e-1)*2**(m-2) for e,(a,b) in enumerate(zip(A,B)))
        for _ in range(2):
            Y=[[rng.randrange(-4,5) for j in range(m)] for i in range(m)]
            check(Y,[rng.randrange(-3,4) for j in range(m)])
        print('slots',m,'degrees 1 to 7, four matrices of coefficients, differences',
              *(b-a for a,b in zip(A,B)))
