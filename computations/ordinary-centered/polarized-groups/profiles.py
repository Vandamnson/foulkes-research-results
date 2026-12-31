"""Test the two-profile obstruction and the character of the joint surplus."""
from collections import Counter
from math import comb
from quotient import binary, product


def character(profile):
    result = [1]
    for v,count in Counter(profile).items():
        result = product(result,binary(count,v))
    return result


def compare(j, extend):
    x = (j+1,)*(j-1)+(j-1,)
    u = (j+1,)*(j-2)+(j,j)
    y = (j,)*j+(j-2,)
    v = (j,)*(j-1)+(j-1,j-1)
    if extend:
        n = (j*j+9*j+32)//2
        c = (1,)*(n-j-6)
        x,u = [a+(n+1,j+2)+c for a in (x,u)]
        y,v = [a+(n,j+3)+c for a in (y,v)]
        assert len(x)+4==n and len(y)+4==n+1
        assert max(x)==n+1 and max(y)==n
        degree = 4*(j+4)
        assert sum(x)+degree == 2*n+j*j+5*j+11 <= 4*(n-1)-degree
        assert comb(2*j+8,j+4)**2*3 > 0
    assert sum(x)==sum(y)==sum(u)==sum(v)
    X,U,Y,V = [character(a) for a in (x,u,y,v)]
    if extend:
        X,U,Y,V = [product(a, binary(1,degree)) for a in (X,U,Y,V)]
    assert Y[:j-1]==X[:j-1] and Y[j-1]==X[j-1]-1
    assert Y[:2]==U[:2] and Y[2]==U[2]-1
    diff=[a+b-c-d for a,b,c,d in zip(Y,V,X,U)]
    assert diff==diff[::-1] and diff[0]>=0
    assert all(diff[k]>=diff[k-1] for k in range(1,len(diff)//2+1))
    if not extend:
        assert diff == [0]*j + list(binary(j-2,j+1)) + [0]*j
    return sum(diff)


if __name__ == "__main__":
    for extend,start,stop in [(False,3,50),(True,4,20)]:
        for j in range(start,stop+1):
            s = compare(j,extend)
            if j in (start,stop):
                print("extended",extend,"j",j,"joint dimension surplus",s)
        print("Verified",stop-start+1,"families")
