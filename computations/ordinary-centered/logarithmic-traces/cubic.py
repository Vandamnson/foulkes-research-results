"""Check the two signed cubic corrections using the exact one-coordinate law."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb,prod,exp,sqrt,pi,log,lgamma,fsum,log1p
from collections import Counter
import sys
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'balanced-flags'))
from check import branch,dim,info
assert __debug__


def fall(n,j):
    return prod(range(n-j+1,n+1))


def exact():
    tests=atoms=0
    for r in range(3,15):
        for k in range(1,r):
            for d in range(1,r+1):
                if d==k:
                    continue
                lower=d<k
                s=r+d if lower else r
                a=r if lower else d
                h=r-k if lower else k
                x=(s,)*h+(0,)*(r-h)
                L=(r+1)*a-h*s
                assert L>=s and h+1<=a
                xi,_,_,v=info(x)
                assert v==Q(h*(r-h)*s*(r+s),r*(r*r-1))
                if 2*k<=r:
                    assert max(xi,s-xi)<=r
                p=Counter()
                for y in branch(x):
                    val=h*s-sum(y)
                    j=s-val if lower else val
                    assert (val>a)==(j<d if lower else j>d)
                    p[j]+=dim(y)
                for j in range(s+1):
                    assert Q(p[j],dim(x))==Q(comb(k+j-1,j)*fall(s,j)*fall(r-1,k),fall(r+s-1,k+j))
                    atoms+=1
                tests+=1
    print('Rectangular tail branching:',tests,'laws,',atoms,'atoms')


def intensity(m,sign):
    # k=m^3, c=2, y=0. Use the finite probability at d and outward ratios.
    k=m**3
    d=k+sign*2*m**2
    b=round(exp(m)*2*sqrt(pi*m))
    r=b-1
    s=r+d if sign<0 else r
    # Factor the exact atom into the binomial term and falling-factorial ratios.
    corr=fsum(log1p(-i/s) for i in range(d))
    corr+=fsum(log1p(-i/r) for i in range(1,k+1))
    corr-=fsum(log1p(-i/(r+s)) for i in range(1,k+d+1))
    atom=lgamma(k+d)-lgamma(k)-lgamma(d+1)
    atom+=k*log(r/(r+s))+d*log(s/(r+s))+corr
    tail=0.
    term=1.
    j=d
    while term>1.e-17:
        if sign<0:
            term*=j*(r-k+s-j)/((s-j+1)*(k+j-1))
            j-=1
        else:
            term*=(s-j)*(k+j)/((j+1)*(r-k+s-j-1))
            j+=1
        tail+=term
    return exp(log(b)+atom)*tail


def main():
    exact()
    print('c=2 and y=0, log(b p) tends to -1 for the adjacent family and +1 for the other')
    for m in [32,48,64,96]:
        pair=[log(intensity(m,sgn)) for sgn in [-1,1]]
        print('m=%d'%m,' '.join('%.3f'%n for n in pair))
    assert abs(pair[0]+1)<.06 and abs(pair[1]-1)<.06


if __name__=='__main__':
    main()

