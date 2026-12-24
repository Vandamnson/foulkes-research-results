"""An idealized system that keeps both the uniform mass and saturated even sites.
This checks the limiting calculations. It is not a computation of plethysm.
"""
from math import log, log1p, exp
from collections import Counter
assert __debug__


def model(m,x,u,L):
    # Equal bit means x. u=D/n and L=log(n^2/B), with q/n=1.
    # s is the uncondensed mass. Fit the mean bit and the even constraints.
    b=2*(m//2)/m
    r=max(0,1-m*(1-x)) if m%2 else 0.
    def evaluate(q):
        # At high occupancy retain the log distance from s=r separately.
        gap=log1p(-r)-q
        s=r+exp(gap)
        if x<s/2:
            y=x/s
            a,d=log(y),log1p(-y)
        elif x>s/2+(1-s)*b:
            if r>0:
                d=gap-log(m*s)
                a=log1p(-exp(d))
                y=exp(a)
            else:
                y=(x-(1-s)*b)/s
                a,d=log(y),log1p(-y)
        else:
            y=.5
            a=d=-log(2)
        A=L+2*log(s)-log1p(1/s)-u/s
        even=max(i*a+(m-i)*d for i in range(0,m+1,2))
        return A+even,-A-m*d,s,y
    lo=0.
    v,w,s,y=evaluate(lo)
    if v<=0:
        return w
    hi=1.
    while evaluate(hi)[0]>0:
        hi*=2
    for _ in range(120):
        mid=(lo+hi)/2
        if evaluate(mid)[0]>0:
            lo=mid
        else:
            hi=mid
    v,w,s,y=evaluate((lo+hi)/2)
    assert abs(v)<1e-6
    if s<1-1e-8:
        extra=(x-s*y)/(1-s)
        assert -1e-7<=extra<=b+1e-7
        if abs(y-.5)>1e-8:
            assert abs(extra-(0 if y<.5 else b))<1e-7
    return w


def predict(m,x,u,L,delta):
    r=max(0,1-m*(1-x)) if m%2 else 0.
    if delta>=1:
        e=max(i*log(x)+(m-i)*log1p(-x) for i in range(0,m+1,2))
        return max(e,log(2)+u-L)-m*log1p(-x)
    if delta>r+1e-8:
        b=2*(m//2)/m
        y=(x-(1-delta)*b)/delta
        return m*b*log(y/(1-y)) if y>.5 else 0.
    assert r>0
    rhs=L+2*log(r)-log1p(1/r)-u/r
    lo,hi=rhs,rhs+m*u/r
    for _ in range(110):
        mid=(lo+hi)/2
        frac=exp(-mid)/(1+exp(-mid)) if mid>0 else 1/(1+exp(mid))
        if mid-m*u/r*frac<rhs:
            lo=mid
        else:
            hi=mid
    return (m-1)*(lo+hi)/2


def main():
    tests=((1,.45,1.,0.),(2,.4,1.,-3.),(2,.6,1.,-3.),
           (3,.8,1.,-2.),(3,.8,1.4,0.),(5,.6,.75,0.),
           (2,.7,.8,0.),(2,.7,.25,0.),(3,.8,.7,0.),
           (3,.8,.4,0.),(3,.8,.3,0.),(5,.9,.5,0.),
           (5,.9,.38,0.),(1,.8,.8,0.))
    count=Counter()
    print("columns chi delta tau    absolute log errors at log R = 100, 10000, 1000000")
    for m,x,d,t in tests:
        errors=[]
        for L in (100,10000,10**6):
            u=d*L+t
            a=model(m,x,u,L)
            b=predict(m,x,u,L,d)
            errors.append(abs(a-b))
            assert min(a,b)>-1e-6
            count["reduced systems"]+=1
            if m==2 and t==-3 and L>100:
                assert abs(b-log(1 if x==.4 else 9/4))<1e-9
            if m==3 and d==.4:
                assert b>0 and L+2*log(.4)-log1p(1/.4)-u/.4<0
                count["fraction term changes sign"]+=1
        print(m,x,d,t,"  "+" ".join(f"{v:.6f}" for v in errors))
        assert errors[-1]<.002
    for k,v in count.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
