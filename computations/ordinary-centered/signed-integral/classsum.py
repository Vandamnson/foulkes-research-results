"""Class sums by exact symmetric-group characters, then three increasing regimes."""
from fractions import Fraction as Q
from math import factorial as fact,prod,log,exp,lgamma
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'virtual-tails'))
from cycles import chi,centralizer
from cycle import part
assert __debug__


def exact():
    checks=negative=0
    worst=0.
    for n in range(2,9):
        types=list(part(n,n))
        sizes={t:fact(n)//centralizer(t) for t in types}
        chars={(l,t):chi(l,t) for t in types for l in types}
        for l in types:
            f=chars[l,(1,)*n]
            eigen=sum(j-i for i,x in enumerate(l) for j in range(x))
            assert f*eigen==n*(n-1)//2*chars[l,(2,)+(1,)*(n-2)]
            assert sum(sizes[t]*chars[l,t]**2 for t in types)==fact(n)
            for B in (12*n,n*n+10*n,100*n):
                for case in (0,1,2,3):
                    def wt(j):
                        if j==1: return 1
                        if case==0: return Q(1,B**(j-1))
                        if case==1: return Q((-1)**(j-1),B**(j-1))
                        if case==2: return Q((j%3)-1,B**(j-1))
                        return Q(int(j==2),B**(j-1))
                    z=sum(Q(sizes[t]*chars[l,t],f)*prod(wt(i) for i in t) for t in types)
                    assert z>0
                    rate=abs(log(float(z))-float(wt(2)*eigen))*B**2/n**3
                    assert rate<24
                    worst=max(worst,rate)
                    negative+=int(wt(2)*eigen<0)
                    checks+=1
    print('Exact class eigenvalues:',checks,'negative leading exponents:',negative)
    print('Largest absolute logarithmic remainder in units n^3/B^2: %.7f'%worst)


def limits():
    print('Trivial and sign eigenvalues for u_l=B^(1-l), relative to the exponential')
    print('    n      B exponent     n^2/B      trivial         sign')
    for n in (100,1000,10000,100000):
        for e in (1.8,1.6,1.5):
            B=n**e
            values=[]
            for sign in (1,-1):
                # Jucys identity in the two one-dimensional cases by insertion.
                from math import fsum, log1p
                values.append(exp(fsum(log1p(sign*i/B)-sign*i/B for i in range(n))))
            print('%6d        %3.1f      %8.3f    %10.6f    %10.6f'%(n,e,n*n/B,*values))
    assert abs(values[0]-exp(-1/6))<.002 and abs(values[1]-exp(-1/6))<.002


if __name__=='__main__':
    exact()
    limits()

