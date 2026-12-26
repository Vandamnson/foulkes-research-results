"""Evaluate the power and derivative lists on integer points modulo a prime."""
from random import Random


def test(k,n):
    p=1000000007
    # Use a moment curve for the linear forms. All n-subsets are independent.
    forms=[[pow(i,j,p) for j in range(n)] for i in range(1,k+1)]
    data=Random(137*k+n)
    basis={}
    for _ in range(k+n):
        v=[data.randrange(1,p) for _ in range(n)]
        z=[sum(a*b for a,b in zip(v,f))%p for f in forms]
        assert min(z)>0
        D=1
        for a in z:D=D*a%p
        omit=[D*pow(a,p-2,p)%p for a in z]
        row=[pow(a,k-1,p) for a in z]
        row+=[sum(forms[i][j]*omit[i] for i in range(k))%p for j in range(n)]
        for i,r in enumerate(row):
            if r==0:continue
            if i in basis:
                row[i:]=[(a-r*b)%p for a,b in zip(row[i:],basis[i])]
            else:
                inverse=pow(r,p-2,p)
                basis[i]=[a*inverse%p for a in row[i:]]
                break
    assert len(basis)==k+n
    print('k N',k,n,'rank',len(basis))


if __name__=='__main__':
    for k,n in [(10,5),(11,6),(13,9),(24,5),(25,5),(36,10),(49,14),(101,5)]:
        test(k,n)
