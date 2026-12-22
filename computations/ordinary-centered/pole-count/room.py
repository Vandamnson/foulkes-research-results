"""Check constants and the degree capacity in the small-count construction."""
from fractions import Fraction
from math import factorial

assert __debug__


def margins():
    lo=sum(Fraction(1,factorial(j)) for j in range(7))
    hi=lo+Fraction(8,7*factorial(7))
    assert lo>Fraction(8,3) and hi<Fraction(68,25)
    assert 1800>32*hi**4
    assert 2*500**3<lo**20
    assert Fraction(7+20,500)<Fraction(2,30)
    assert 1000**3*(2*10**7)**2<10**24
    print("output log-ratio above 4, input exponent at most 27/500 times Z")
    print("uniform conversion inequality true")


def scale(j):
    # L=2^(3j), a=2^s. H=log a>s/2, so L <= H^2.
    s=2**((3*j+1)//2+1)
    a=2**s
    L=2**(3*j)
    assert (s//2)**2>=L
    B=(a//L)**2
    Z=a//(2**(2*j))
    assert Z**3==a*B
    N=Z//30
    J=9*a//10
    U=B//(4*N)
    assert 5*N*U>=B and 4*N*U<=B
    assert 27*Z<=2*500*N
    assert 500*N>10*Z
    # Test the smallest and largest permitted tail sizes and the example.
    h=Z//2000
    p0=2*((2000*a+Z)//4000)
    for p in (a//2,a+Z//1000,p0):
        assert 3*(p-2)>=a
        assert 2*(p-2)<N*J
        assert U*(p-2)>=1800*N*N
        assert 10*2*(p-2)<N*p
        assert N+1<=J and B-a-N*U>=2
    b=a+1
    w=p0-2*(h-1)
    assert a<p0<=a+Z//1000 and w%2==0 and 2<=w<=a
    assert abs(p0+w-2*a)<=4
    assert h+2<a and 2*B+p0<=a*b
    assert B-w<=2*(b//2)*((a-h-2)//2)
    assert p0//2<=J and B-a-1+p0//2>=2
    # log L > 3j/2. The example exceeds the height bound if h*log L>sqrt B.
    assert h*3*j*L>2*a
    print(s,3*j, (U*(p0-2))//(N*N), p0+w-2*a)


if __name__=="__main__":
    margins()
    print("log2(a) log2(L) floor(U*D/N) p+w-2a")
    for j in (8,9,10):
        scale(j)
