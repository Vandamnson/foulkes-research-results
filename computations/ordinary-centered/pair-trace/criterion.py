"""Exact tests for the height and row conditions in the pair-trace argument."""
from dataclasses import dataclass
from itertools import accumulate
from fractions import Fraction


@dataclass(frozen=True)
class Data:
    h: int
    d: int
    m: int
    p: int
    energy: int
    squares: int

    @property
    def c(self):
        return self.h//4

    @property
    def w(self):
        return self.c+1-self.p

    def passes(self):
        return 6*self.p<=self.h and 100*self.energy<=self.h**3


def data(mu):
    """mu is the nonempty partition below the first row."""
    assert mu and all(x>=y>0 for x,y in zip(mu,mu[1:])) and mu[-1]>0
    h,d=len(mu)+1,sum(mu)
    cutoff=h//4+1
    if d>=(h-1)*cutoff:
        p=d//cutoff
    else:
        p=max((k for k,u in enumerate(accumulate(mu),1) if k*cutoff<=u),default=0)
    w=cutoff-p
    return Data(h,d,mu[0],p,sum(u*max(0,u-w) for u in mu),sum(u*u for u in mu))


def audit(h):
    # Worst integral margins, for all h<=a and all m>a simultaneously.
    c,p,H,u=h//4,h//6,(h+6)//7,h//48
    assert h>75 and p>=1 and c+1<=h//3
    assert 5*p<=h-2 and h-1-p>=2
    # Prefix argument for d+m<=hc. Test the largest possible RHS over m>h.
    assert 2*p<h-2
    assert 2*(h+1)*p+(h-2)*((c+1)*p-(h-c))<=h*c*p
    # Sparse upper band and both raw choice intervals.
    assert 100*6*17>48*7*28 and 7*H>=h>=48*u
    assert h-H+1>6*h//7
    assert 2*(2*(h-H+1)-(h+p+u)+1)>=h
    assert 2*(h+2-2*H-u+1)>=h and h-2*c>=(h+1)//2
    count=(h+1)//2-1-2*(p-1)
    assert 6*count>=h
    # Minimum pair eigenvalue and the net charge, with no floating point.
    assert 6*(c+1-u)*(h-c-1-u)>=h*h
    assert 5*((H-u)*h**3*100-36*(H+u)*h**3)>=6*36*H*h**3


def family(n):
    a,b,h,r,s=640*n,768*n,512*n,2*n,80*n
    mu=(b,)*r+(s,)*(h-r-1)
    result=data(mu)
    assert result.h==h and result.d==42336*n*n-80*n and result.d+b<=a*b
    assert result.p<=28*n+2*n//3 and result.w>s
    assert result.energy==r*b*(b-result.w) and result.passes()
    assert 100*result.squares>h**3 and s%2==b%2==0
    assert 100*r*b*b<h**3 and 16*max(a-h+1,b-a)*result.d>h*h
    return result


if __name__=="__main__":
    for h in range(76,200001):
        audit(h)
    print("All height margins checked from 76 through 200000")
    print("Net factor from the trace bound",Fraction(41*100,48*36)-Fraction(55,48))
    for n in range(1,251):
        r=family(n)
        if n in (1,2,10,250):
            print("strict family",n,r,"w",r.w)
    for mu in ((121,)+(1,)*118,(301,)*2+(20,)*297,(510,)*2+(32,)*497,
               (768,)*2+(112,)*509,(768,)*8+(10,)*503):
        r=data(mu)
        print("test",r,"squares pass",100*r.squares<=r.h**3,"row test",r.passes())
