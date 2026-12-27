"""Boundary arithmetic for the all-gap comparison. Logs only for endpoints."""
from collections import Counter
from math import isqrt
from decimal import Decimal as D, localcontext
from random import Random

assert __debug__
B=2**24
R=Random(63489028)


def check(a,H,g,delta):
    # Largest legal P and the size constraints on Delta.
    P=a//(64*B)
    assert 2**30*delta<=a*a and 16*delta<=16*g*P+a
    X=a+delta
    l=1+(5*delta+a)//(2*a)
    md=min(g,isqrt(X),X//(32*H))
    s=md//256
    w=(s+l-1)//l
    assert 5*X<=6*a*l and 2000*l<=md
    assert md+1<=260*s and w*l<=2*s
    assert 10000*w*w<=a and 2*s+l<=g
    N=(a-32*w)//(320*w)
    assert 350*w*N>=a
    assert 5*(H+6*s)<=N and 4*(a//5+H+2*s)<=a
    # Mean at the extrema j=h or a and low cost between 0 and la/32.
    assert 20*(32*(a-H+2+l+delta)-l*a)>=7*32*a*(l+1)
    assert 50*(a+l+delta)<=31*a*(l+1)
    assert a//16-2*(P+l)-2>=a//32
    assert 4*(7*a//10+a//32+w)<=3*a
    assert 4*(4*a//5-P)>=3*a
    return 'g' if md==g else ('root' if md==isqrt(X) else 'height')


def main():
    av=[3*2**30+j for j in range(20)]+[2**k-1 for k in range(32,160)]
    trials=Counter()
    with localcontext() as ctx:
        ctx.prec=70
        for a in av:
            x=D(a).ln()
            assert D(a).sqrt()>=2500*x and 2**16*x<=D(a)/64
            assert D(10)*(a+1)*a**3*(-2048*x/400).exp()<D(1)/4
            assert 20*D(a)*(-2**16*x/6500).exp()<D(1)/4
            H0=isqrt(a)//64
            H1=int(a/(2**20*x*x))
            p=a//(64*B)
            g0=int(65536*x)+1
            for H in {2,H0,max(H0,H1),H0+1 if H1>H0 else H0}:
                assert 10**6*H<=a
                assert D(a)/(32*H)>=2500*x
                assert 180*2*x*(2*x+H)/a<=D(1)/8
                if H>H0:
                    assert B*p+2*p+2**15*H*x*x<=D(a)/16
                for g in [g0,g0+1,max(g0,isqrt(a)),max(g0,H),
                          max(g0,p//8),a,2*a,p*a//5]:
                    cap=min(a*a//2**30,g*p+a//16)
                    ds={0,cap,min(cap,a//5),min(cap,a//5+1),min(cap,g*H),
                        min(cap,g*g),min(cap,1024*H*H),R.randint(0,cap)}
                    for d in ds:
                        trials[check(a,H,g,d)]+=1
            if a in (av[0],av[-1]):
                print('a',a,'P ceiling',p,'height allowances',H0-2,H1-2)
    assert min(trials.values())>0 and len(trials)==3
    print('accepted (by controlling term)',dict(sorted(trials.items())))
    assert (D(5).ln()/260)>D(1)/200
    assert (D(3)*D(8).sqrt()/D(B).sqrt())<D(1)/400
    assert 840*(D(1)/(32*256)+D(6)/256**2)<D(1)/5
    assert 6400*6500<=100*10**8
    print('compression and insertion rate checks passed')


if __name__=='__main__':
    main()
