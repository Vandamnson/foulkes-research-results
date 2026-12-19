"""Integer tests for the finite comparison. No plethysm routines required."""
from dataclasses import dataclass
from fractions import Fraction
from itertools import accumulate


@dataclass(frozen=True)
class Data:
    a: int
    h: int
    c: int
    t0: int
    g: int
    p: int
    f: int
    u: int
    d: int

    def bounds(self):
        a,h,c,t,g,p,f,u,d = (self.a,self.h,self.c,self.t0,self.g,
                              self.p,self.f,self.u,self.d)
        H = a-t+1
        D = min(h-2*c,2*t-a)
        J = D-2*f-1
        lower = min(H*J,(H-g*u)*(J+(2-g)*u))
        upper = H*min(p*(p-1),(a-h+1)*(2*d//(h+1)))
        return lower,upper

    def passes(self):
        lo,hi = self.bounds()
        return (self.p<=min(self.h-3,self.t0-self.c) and self.t0+self.g*self.u<=self.a
                and lo>=hi>0)


def cutoffs(a,h):
    return h//4,(2*a+h+3)//4


def criterion(a,b,mu,c=None,t0=None):
    """Return the data of Section 2, or None outside its initial hypotheses."""
    h,m,d = len(mu)+1,mu[0],sum(mu)
    assert all(x>=y>0 for x,y in zip(mu,mu[1:])) and d+m<=a*b
    if c is None:
        c = cutoffs(a,h)[0]
    if t0 is None:
        t0 = cutoffs(a,h)[1]
    if not (2<=a<min(b,m) and h<=a and 1<=c<t0<=a and d+m<=a*c):
        return None
    M = (0,*accumulate(mu))
    p = max(s for s in range(h) if s*(c+1)<=M[s])
    f = max(s for s in range(h-1) if a+1+s*(c+1)+s*(s-1)//2<=M[s+1])
    u = max(s for s in range(h-1) if a+1+s*(t0+1)<=M[s+1])
    return Data(a,h,c,t0,min(b,m)-a,p,f,u,d)


def endpoint(h,a,g):
    # Simultaneously bound all possible shapes by the permitted area.
    z = max(g,a-h+1)
    d = h*h//(16*z)
    if d<=a:
        return False
    c,t = cutoffs(a,h)
    assert h>=17 and 2*d<=a*c
    p = d//(c+1)
    u = (d-a-1)//(t+1)
    f = 0
    while (f+1)*(c+1)+f*(f+1)//2<=d-a-1:
        f+=1
    assert p<=min(h-3,t-c) and 12*g*u<h and 4*(a-t+1)>a
    assert (16*(f+1)<3*h if z==1 else 4*z*f<h)
    data = Data(a,h,c,t,g,p,f,u,d)
    lo,hi=data.bounds()
    assert lo>hi>=0 and data.passes(),data
    return True


def family(n):
    a,b,r,s=64*n+1,64*n+2,2*n,2*n
    mu = (b,)*r+(s,)*(a-1-r)
    d=sum(mu)
    assert d==252*n*n+4*n and 16*d<a*a
    assert b%2==s%2==0 and 0<s<b and r<a-1
    data=criterion(a,b,mu)
    assert data.passes() and data.bounds()[0]>data.bounds()[1]
    return data


if __name__=="__main__":
    total=0
    for h in range(17,1001):
        for a in range(h,h+h//16+1):
            for g in range(1,h//16+1):
                total+=endpoint(h,a,g)
    print("Area envelope, nonvacuous parameter tuples through height 1000",total)
    for n in range(1,501):
        k=family(n)
        if n in (1,2,10,100,500):
            print("strict family",n,k,"A, B",k.bounds(),"ratio",Fraction(*k.bounds()))
    for a,b,mu in [(160,161,(161,)*6+(10,)*153),
                   (200,203,(210,)*3+(14,)*195),
                   (90,94,(94,)*3+(2,)*85),
                   (100,101,(101,)*25+(8,)*74)]:
        k=criterion(a,b,mu)
        print("finite test",k,"A, B",k.bounds() if k else None,
              "passes",bool(k and k.passes()))
