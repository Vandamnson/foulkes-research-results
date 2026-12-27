"""Tests of inequalities on insertion counts and large numerical parameters.
Use exact integers for capacity and interval comparisons and 80-place
decimal logarithms for stress tests of the analytic inequalities.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction
from math import isqrt
from random import Random
from halving import plan

assert __debug__
RNG=Random(405622)


def log1(x,y):
    # Avoid losing tiny positive logarithms in very sparse cases.
    t=D(x)/D(y)
    if t<D('1e-32'):
        return t*(1-t/2+t*t/3)
    return (1+t).ln()


def growth(a,g,start,out):
    used=[f for f,d in out.items() if d<start[f]]
    u={f:start[f]-out[f] for f in used}
    upper=max([f for f in used if u[f]>=out[f]],default=0)
    cost=sum(f*u[f] for f in used)
    assert sum(u.values())<=g
    R=L=gain=D(0)
    w={}
    for f in used:
        d=out[f]
        assert d>=2**39*f
        w[f]=min(u[f],d+a*f//upper) if f<=upper else u[f]
        # a is a power of two in these tests.
        R+=f*log1(u[f],d)
        L+=f*log1(w[f],d)
        p=d//2**39
        n=512*f
        assert (p+n+2)*2**29<=d
        s=w[f]//2**25
        gain+=D(n-1)/3*log1(3*s,p+n+2)
    assert sum(w.values())<=min(g,3*a)
    assert R<=3*L+D(cost)/a
    assert gain>=52*R-54*D(cost)/a-len(used)
    return cost,sum(v//2**25 for v in w.values()),bool(upper),len(used)


def donors(a,g,j,delta,peak):
    z=a+g-j
    Z=min(z,a)
    P=a//2**120
    assert delta<=g*P and delta<(P+1)*(a//8+1)
    if z<8:
        assert 5*(j+1+delta-9*a//20)>a
        assert 10*(j+1+delta-2*a//5)<7*a
        return
    l=2+2*delta//a
    count=peak+(isqrt(Z) if Z>=2**20 else 0)
    assert count*4096<=a and 2*l-1+2*count<=z
    assert 512*a+96*(delta+2*a)<=l*512*a
    total=j+2*l-1+delta
    lo=total//l
    hi=(total+l-1)//l
    assert lo*100>=49*a and hi*1000<=751*a
    assert (hi+2*count)*100<=76*a
    assert 4*a//5-P>=Fraction(76*a,100)
    assert P-1+2*l<=4*P+6
    assert (lo-a//32-a//4)*8>a and (hi-a//5)*10<7*a
    assert a//4-(a+4)//5+1-2*(4*P+6)-1>=a//32
    assert a//16+a//2**50+2*count<=a//8
    assert -115*D(2).ln()+D(27)<=-75*D(2).ln()


def support():
    count=0
    for b in (120,121,130,161,256,512,2048):
        a=2**b
        for e in sorted({20,21,22,32,b//2,b-1,b}):
            for Z in {2**e,min(a,2**(e+1)-1)}:
                x=D(Z).ln()
                s=2**((Z.bit_length()-1)//3)
                if s**3<Z:
                    s*=2
                last=2**((Z.bit_length()-1)//2)
                assert s<=last
                assert last.bit_length()-s.bit_length()+1>=x/8
                for r in {s,last,2**((s.bit_length()+last.bit_length()-2)//2)}:
                    N=(a//(512*r*4))//16
                    p=int(D(a)/(2**45*x))
                    assert N*2**16*r>=a
                    assert (N-1)*2**17*r>=a
                    assert (p+r+2)*D(2**44)*x<=a
                    assert D(r)*log1(N-1,p+r+2)>=40*x
                    count+=1
    print('support intervals',count)


def main():
    support()
    calls=heavy=mixed=0
    for e in (120,128,155,180,256,512):
        a=2**e
        P=a//2**120
        for n in (2,2**19,2**50):
            j=a-min(a//2**50-2,a//n)
            for g in (1,7,8,9,2**20-1,2**20,a-1,a,2*a,P*a//10):
                upper=min(g*P,(P+1)*a//8)
                for delta in {0,1,min(a//2-1,upper),min(a//2,upper),upper}:
                    donors(a,g,j,delta,min(g,3*a)//2**25)
                    calls+=1
        for _ in range(90):
            g=RNG.randrange(1,2**RNG.randrange(8,e+max(1,e-123)))
            maxf=min(P,(P+1)*a//(8*g))
            assert maxf>=1
            fs=sorted({1,2**(maxf.bit_length()-1)}|
                      {2**RNG.randrange(maxf.bit_length()) for _ in range(5)})
            total=g+a-4*a//5-P
            cut=sorted([0,total]+[RNG.randrange(total) for _ in range(len(fs)-1)])
            start={f:cut[j+1]-cut[j] for j,f in enumerate(fs)}
            losses={f:RNG.randrange(a//(len(fs)*2**50)) for f in fs}
            for out,bits,last,u in plan(start,g,losses,2**40):
                cost,peak,cap,many=growth(a,g,start,out)
                donors(a,g,a-RNG.randrange(a//2**50-1),cost,peak)
                calls+=1
                heavy+=cap
                mixed+=many>1
    print('donor checks',calls,'significant compression',heavy,'multiple groups',mixed)
    assert heavy and mixed


if __name__=='__main__':
    with localcontext() as ctx:
        ctx.prec=80
        main()
