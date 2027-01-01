from itertools import product
from math import comb, prod
from fractions import Fraction


def fall(x,k):
    return prod(range(x-k+1,x+1))


def C(n,s,m,j,k=4):
    return sum((-1)**i*comb(k,i)*fall(m-j,k-i)*fall(j,i)*fall(n-s,i)*fall(s,k-i)
               for i in range(k+1))


def pair(k,n,s,N,r,e):
    m=n*N+r+e
    A=Fraction(1)
    ans=0
    for l in range(N+1):
        j=r+n*l
        ans+=A*C(n,s,m,j,k)
        if l<N:
            A*=Fraction(fall(m-j,k)*fall(j+s,k),fall(j+n,k)*fall(m-j-s,k))
    return ans


def U(n,s,i,M,r,e,k=4):
    m=n*(M+i)+r+e
    coef=[C(n,s,m,r+n*j,k) for j in range(k+1)]
    total=0
    for d in range(k+1):
        total+=coef[0]*fall(M,d)*prod(range(i+d+2,i+k+2))
        coef=[b-a for a,b in zip(coef,coef[1:])]
    return total


def newton(dim,fn):
    """Return coefficients in the product binomial basis."""
    if not dim:
        return (fn(),)
    rows=[newton(dim[1:],lambda *y:fn(x,*y)) for x in range(dim[0]+1)]
    out=[]
    while rows:
        out.extend(rows[0])
        rows=[tuple(b-a for a,b in zip(s,t)) for s,t in zip(rows,rows[1:])]
    return tuple(out)


def positive(coeff):
    return coeff[0]>0 and min(coeff)>=0


def cases(k=4,b0=19,n0=37):
    for n in (b0,b0+1):
        for up in range(1+n%2):
            for i0 in (0,1):
                num=0
                low=None
                for r,e in product(range(k),repeat=2):
                    def f(x,y,z):
                        a=n+2*x
                        return U(a,a//2+up,i0*(z+1),y+1-i0,r,e,k)
                    data=newton((2*k,k,2*k*i0),f)
                    assert positive(data), (n,up,i0,r,e,min(data))
                    num+=1
                    low=min(low or data[0],data[0])
                print("Large",n,up,i0,num,low,flush=True)
    for n in range(2*k+1,b0):
        for up in range(1+n%2):
            num=0
            low=None
            for r,e in product(range(k),repeat=2):
                for j in range(n0+1):
                    def f(y,z):
                        return U(n,n//2+up,j+z,n0-j+y,r,e,k)
                    data=newton((k,2*k*int(j==n0)),f)
                    assert positive(data), (n,up,r,e,j,min(data))
                    num+=1
                    low=min(low or data[0],data[0])
            print("Small",n,up,num,low,flush=True)
    for n in (b0,b0+1):
        for r,e in product(range(k),repeat=2):
            if r+e<k:
                continue
            dat=newton((k,),lambda x:C(n+2*x,n//2+x,r+e,r,k))
            assert positive(dat) or positive(tuple(-z for z in dat)), (n,r,e,dat)
    exceptions=0
    for n in range(2*k+1,b0):
        for N in range(n0):
            for z in range(2*k-1):
                pars=[(r,z-r) for r in range(k) if 0<=z-r<k]
                if n*N+z<k:continue
                s=n//2
                if any(pair(k,n,s,N,r,e)==0 for r,e in pars):
                    print("exceptional shift",n,N,z)
                    s=k
                    assert all(pair(k,n,s,N,r,e) for r,e in pars)
                    exceptions+=1
    print("Exceptional shifts",exceptions)


if __name__=="__main__":
    cases()
