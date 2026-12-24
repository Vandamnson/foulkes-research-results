"""Check the two equal-area families in Ratio, using compressed rows."""
from math import isqrt, log, log1p, exp
from fractions import Fraction as Q
assert __debug__


def square(d):
    w=isqrt(d-1)+1
    return [(w,d//w)]+([(d%w,1)] if d%w else [])


def log_product(a,rows):
    n=sum(m for w,m in rows)
    t=sum(m*w for w,m in rows)
    assert all(w>0 and m>0 for w,m in rows) and n+2<=a
    assert all(w>=v for (w,m),(v,j) in zip(rows,rows[1:]))
    value=sum(m*log1p(w/a) for w,m in rows)
    lower=sum(Q(m*w,a+w) for w,m in rows)
    assert float(lower)-1e-12<=value<=t/a+1e-12
    return value


def main():
    print("c   tau   log10(a)   unclipped products    clipped products")
    count=0
    for c,tau in ((1,-.85),(2,-1.5),(.5,-.45)):
        for power in (4,8,16,32,64):
            a=10**power
            n=a+1
            b=int(a*a/log(a))
            d=int(a*(log(log(a))+tau))
            q=int(c*a)
            one=[(q,1)]+square(d)
            two=square(d+q)
            first=a*n-b-(d+q)
            for rows in (one,two):
                assert first>=b>=rows[0][0]
                assert first+b+sum(w*m for w,m in rows)==a*n
            p,r=(exp(log_product(a,rows))*b/a**2 for rows in (one,two))
            print(f"{c:.1f} {tau:5.2f}     {power:2d}       {p:8.6f} {r:8.6f}     {max(p,1):8.6f} {max(r,1):8.6f}")
            assert p<1<r and -c<tau<-log1p(c)
            count+=1
            if power>=16:
                assert abs(p-(1+c)*exp(tau))<1e-6 and abs(r-exp(c+tau))<1e-6
    print("matched totals and different predictions",count)


if __name__=="__main__":
    main()
