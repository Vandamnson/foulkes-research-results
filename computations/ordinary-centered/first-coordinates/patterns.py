"""Exhaustive residual patterns, removing all occurrences of the two
evaluated factors before computing the new degree and length estimates."""
from itertools import combinations_with_replacement, product
assert __debug__


def check(row):
    K=len(row)
    n1=row.count((2,1,1,1))
    n2=row.count((1,2,1,1))
    n=sum(t==1 for s,t,i,j in row)
    ell=sum(i for s,t,i,j in row)
    r=sum(j for s,t,i,j in row)
    g=sum(s-i for s,t,i,j in row)
    B=sum(max(t-2,0) for s,t,i,j in row)
    D=2*(K-ell)+g-n+B
    J=D+ell-r
    H1=g-n1
    H2=sum(t-j for s,t,i,j in row)-n2
    h=row.count((2,1,1,0))
    l=row.count((1,2,1,0))
    k=K-n1-n2
    z=k-h-l
    assert 0<=D<=2*J and 0<=k<=J and 0<=z<=D
    assert H1<=J and H2<=2*J and H1+H2<=2*J-(K-ell)
    assert h+1+l+2*z<=J+D+1
    assert sum(i==j for s,t,i,j in row)-n1-n2<=z
    assert 5*k+max(H1,H2)<=7*J
    return bool(n1*n2)


if __name__=='__main__':
    slots=[(s,t,i,j) for t in (1,2,3) for s in (range(t+2) if t>1 else [2])
           for i,j in product(range(min(s,1)+1),range(2))]
    both=total=0
    for m in range(1,5):
        for row in combinations_with_replacement(slots,m):
            both+=check(row)
            total+=1
    print("patterns",total,"both symmetric powers positive",both)
