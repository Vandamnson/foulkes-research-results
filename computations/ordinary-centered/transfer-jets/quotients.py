"""Taylor polynomials x^m y^n with y=x+u, including negative n."""
from math import comb
from random import Random
from fractions import Fraction as Q
assert __debug__


def coeff(n,i):
    return comb(n,i) if n>=0 else (-1)**i*comb(i-n-1,i)


def form(m,n,T):
    # Return the total degree and the coefficients of x^(degree-i) u^i.
    degree=m+n
    co=tuple(coeff(n,i) for i in range(T+1))
    assert degree>=0 and all(i<=degree or a==0 for i,a in enumerate(co))
    return degree,co


def mult(a,b):
    d,x=a
    e,y=b
    assert len(x)==len(y)
    return d+e,tuple(sum(x[j]*y[i-j] for j in range(i+1)) for i in range(len(x)))


def test(L,p,T,s,r,rp,extra):
    assert 1<=p<=L and rp>=r and (s>=T or s==r==0)
    c=L*(L+1)
    C=c+L
    D=c+C
    B=C+2*T
    A=form(s+r,L-r,T)
    g=rp+extra+1
    a=s+B+p*B+D+T+3
    s0=s+L+T
    assert mult(A,form(-s-r,s+r+T,T))==form(0,s0,T)
    assert mult(form(0,s0+g+c,T),form(s+g+B,-s0-g-c,T))==form(s+g+B,0,T)
    floor=max(0,rp-p)
    for J in [0,1,1+(p-1)*B]:
        high=s+rp+B+J
        raw=form(high,L-rp,T)
        assert mult(A,form(B+J+rp-r,r-rp,T))==raw
        # Fixed lifts may occupy up to p old positions.
        assert mult(raw,form(0,floor,T))==form(high,L+floor-rp,T)
        assert mult(form(high,0,T),form(-high,a-p+floor,T))==form(0,a-p+floor,T)
        assert mult(mult(raw,form(0,rp,T)),form(0,C-L,T))==form(high,C,T)
    return rp>L


def mixed():
    # Compare to a direct multivariate inverse via convolution, with x fixed
    # nonzero at a test point. u is an arbitrary linear combination of t1,t2.
    rng=Random(907)
    hits=0
    for T in range(1,12):
        for n in [-37,-8,-1,0,2,31]:
            x=Q(rng.randrange(2,9))
            y,z=Q(rng.randrange(1,6)),Q(rng.randrange(2,7))
            m=T-n
            d,v=form(m,n,T)
            prev={(0,0):x**m}
            for _ in range(abs(n)):
                nxt={}
                for k in range(T+1):
                    for i in range(k+1):
                        j=k-i
                        vals=prev if n>0 else nxt
                        term=y*vals.get((i-1,j),0)+z*vals.get((i,j-1),0)
                        old=prev.get((i,j),0)
                        nxt[i,j]=x*old+term if n>0 else (old-term)/x
                prev=nxt
            for k in range(T+1):
                for i in range(k+1):
                    assert prev.get((i,k-i),0)==v[k]*comb(k,i)*x**(d-k)*y**i*z**(k-i)
                    hits+=1
    print("two-variable coefficients",hits)


if __name__=="__main__":
    n=neg=0
    for L in range(2,11):
        for p in range(1,L+1):
            for T in [0,1,2,5,11,16]:
                for s,r in [(0,0),(T,0),(T,L+4),(T+4,3*L)]:
                    for rp in sorted({r,r+1,r+L,r+L+2,r+2*L+10}):
                        neg+=test(L,p,T,s,r,rp,2*p)
                        n+=1
    print("settings",n,"with negative receiving exponent",neg)
    mixed()
