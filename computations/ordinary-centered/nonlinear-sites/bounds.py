"""Integer certificates for the cutoffs, simultaneous sum and examples."""
from math import comb
from random import Random
from fractions import Fraction as F


def margins(c,t):
    assert t>=1 and c>=10**16*t
    l=c//10000
    size=c//8-(c+15)//16+1
    assert size>=2*l and (c+15)//16>=512*t+2
    assert 4*((t*c)//(t+2)-512*l)>c
    assert 100*(t*c-512*t*l)>=94*t*c
    assert 100*((t+1)*c+l)<=201*t*c
    choices=c//(t*2**22)
    assert 2**23*choices*t>=c
    assert 256*t*choices*16384<=c
    assert 128*256*t*t*choices*128<=t*c
    assert 100*(94*t*c-100*128*256*t*t*choices)>=9000*t*c
    assert 9*t*c>10*448*t*(64*t+448*t)
    u=64*t*(384*t-1)
    assert 8*(448*t+1)*(201*t*c+100*u)<100*u*c
    assert 60*201*t*c<100*128*t*c
    assert 50*(60*l+c)<60*c
    # D0^128/(2^512*64*x) >= 2*x^60.
    assert choices**128 * t**61 >= 2**519*c**61


def reduction(a):
    c=a//10**8
    s=c//10000
    H=20000*c
    assert c>0 and a<2*10**8*c and 10**16*a*a<=10**34*c*c
    assert 5*H+4<=a//100 and 1000*(4*H+4)<a
    assert 2*c-s>c and H//10000>=2*c and 1000*H<=a
    assert c**60>=a**45
    assert F(1,c**60)+F(1,H**60)+F(a**40,1+a**40)<=1-F(1,3*a**40)


def main():
    assert (10**16)**67>=2**3463
    rng=Random(6843)
    checks=0
    for t in list(range(1,1001))+[10**k+j for k in (5,15,40,100) for j in range(20)]:
        for c in (10**16*t,10**16*t+rng.randrange(2**32),10**43*t-1):
            margins(c,t)
            checks+=1
    print("threshold, degree and gain margins",checks)
    for t in range(1,101):
        c=t*10**16
        # Exact count before replacing each factorial by its bound.
        ordered=sum(F(comb(3*t*c,j),prod) for j,prod in factorials(t))
        assert ordered<=(64*c//t)**t
    print("multiset count majorants",100)
    count=0
    for k in (34,35,60,100,151):
        for _ in range(40):
            reduction(10**k+rng.randrange(1,10**k))
            count+=1
    print("increment reduction margins",count)


def factorials(t):
    prod=1
    for j in range(t+1):
        if j:
            prod*=j
        yield j,prod


if __name__=="__main__":
    main()
