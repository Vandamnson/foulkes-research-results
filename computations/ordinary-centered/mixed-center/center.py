"""Exact lower-alphabet coefficient with one lower row and upper letters at 1."""
from math import comb,exp,fsum
assert __debug__


def upper_dimension(n,d,r,c):
    # Return [z^c](1-z)^r [v^n] prod_j(1-eps v z^j)^(-eps D_j).
    # First handle j>=1 by both its degree and occupied site count.
    eps=(-1)**c
    D=comb(d+r-1,r-1)
    def power(A,i):
        return comb(A+i-1,i) if eps==1 else comb(A,i)
    F=[[0]*(c+1) for i in range(c+1)]
    F[0][0]=1
    for j in range(1,c+1):
        m=comb(d+j+r-1,r-1)
        P=[power(m,i) for i in range(c//j+1)]
        for total in range(c-j,-1,-1):
            for used,w in enumerate(F[total][:total+1]):
                if w:
                    for i in range(1,(c-total)//j+1):
                        F[total+i*j][used+i]+=w*P[i]
    # j=0 holds the unoccupied sites.
    free=[power(D,n-u) for u in range(c+1)]
    A=[sum(x*y for x,y in zip(row,free)) for row in F]
    value=sum((-1)**i*comb(r,i)*A[c-i] for i in range(min(c,r)+1))
    assert 0<=value<=A[c]
    return value


def predict(n,d,r,c,x):
    D=comb(d+r-1,r-1)
    N=n-r
    z=c/(N+c)
    ell=fsum(1/(d+i) for i in range(1,r))
    scale=D**n*comb(N+c-1,c)
    from math import factorial
    raw=(x*factorial(n))/scale*exp(-ell*c)
    return raw,raw*exp(-(-1)**c*(n*n/(2*D))*(1-z)/(1+z))


def grid():
    print(' n   r   c   parity     ratio w/o cycles    ratio with cycles')
    for r in (3,4):
        for n in (24,48,96,192,384):
            for c in (n//2,n//2-1):
                d=n-c
                x=upper_dimension(n,d,r,c)
                raw,corrected=predict(n,d,r,c,x)
                print('%3d %3d %3d    %+d      %14.6f       %14.6f'%
                      (n,r,c,(-1)**c,raw,corrected))


if __name__=='__main__':
    grid()

