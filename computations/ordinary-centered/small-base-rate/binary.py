"""Exact adjacent ratio for two tied upper parts and a tail of twos."""
from pathlib import Path
from fractions import Fraction
import sys
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'mixed-center'))
from mixed import mixed,direct
assert __debug__


def coefficients(n,d):
    # Through the center of the Gaussian binomial. Coefficients times 1-t
    # are binary multiplicities in decreasing highest weight.
    limit=n*d//2
    q=[1]+[0]*limit
    for i in range(1,n+1):
        t=d+i
        for k in range(limit,t-1,-1): q[k]-=q[k-t]
        for k in range(i,limit+1): q[k]+=q[k-i]
    return [x-y for x,y in zip(q,[0]+q)]


def ground(n,d,z):
    assert (n*d-z)%2==0
    return coefficients(n,d)[(n*d-z)//2]


def trial(a):
    d=a-2
    s=ground(a,a-1,0)
    pos=coefficients(a-1,d)
    main=sum(pos[((a-1)*d-y)//2] for y in range(2*(a-1),-1,-4)
             if y<=(a-1)*d)
    t=main-ground(a,d,d)+ground(a+1,d,0)
    assert t>=s>=0
    if a<=14:
        x=(a*(a-1)//2,)*2
        assert s==mixed(a,a-1,1,x,())
        assert t==mixed(a+1,a-2,1,x,(2,))
        if a<=5:
            lam=tuple(v+2 for v in x)+(2,)*(a-2)
            assert s==direct(a,a+1,lam) and t==direct(a+1,a,lam)
    return s,t,main


if __name__=='__main__':
    print('a    digits S   digits T   8T/(a^2 S)   T/main')
    for a in list(range(4,15))+[16,24,32,48,64,96,128,192,256]:
        s,t,main=trial(a)
        if s:
            print('%3d  %8d   %8d   %10.7f   %10.7f'%(
                  a,len(str(s)),len(str(t)),float(Fraction(8*t,a*a*s)),float(Fraction(t,main))),flush=True)
        else:
            print('a',a,'source 0, target',t)
    print('Mixed cross-checks:',22,'unshifted checks:',4)

