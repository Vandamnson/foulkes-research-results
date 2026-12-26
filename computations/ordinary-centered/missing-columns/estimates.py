"""Integer checks for the derivative and profile bounds and the two parities."""
from splits import cutoff
from random import Random
from fractions import Fraction
from math import factorial
assert __debug__


def even_up(t): return t+t%2


def test(q,g,l,e,b,z):
    m=even_up(q+1)
    r=q+1
    p=r+l
    M=b+g-e
    U=cutoff(M)
    assert e<13*q and b>=5*g+3*m*U+13*q
    assert M>6*g+3*m*U
    assert M>r*(U-1)+6*g-2*e+5*r-4
    assert M>(2*m+1)*(U-1)+4*g
    assert b>=5*g+2*m and b>=4*m
    assert M//2+2*m<=b
    assert b-p-(g-e+2*p-2)>=l
    assert z<=p-1
    h=min(z,l)
    top=q*l+l-h-max(0,h-r)
    J=top+g-q*l
    free=2*(g-e-1+p+z)
    assert J+free<=3*g-2*e-2+3*l+3*r+2*(z-h)<=6*g-2*e+5*r-4
    return J+free==6*g-2*e+5*r-4


def at_width(q,g,e):
    # Find a sufficient even width close to the boundary by bisection
    # on even integers. No monotonicity assertion near a ceiling jump.
    m=even_up(q+1)
    lo=even_up(5*g+13*q)
    hi=lo
    def good(b): return b>=5*g+3*m*cutoff(b+g-e)+13*q
    while not good(hi): hi*=2
    while hi-lo>=4:
        middle=even_up((lo+hi)//2)
        if good(middle): hi=middle
        else: lo=middle
    assert good(hi)
    return hi


if __name__=="__main__":
    rng=Random(2423)
    count=sharp=0
    for q in (1,2,3,4,7,18,53,108,7901):
        for g in (0,1,2,10,10**6,10**12,10**25):
            for e in (0,1,q,13*q-1):
                b=at_width(q,g,e)
                for l in sorted({min(1,g),g,rng.randint(min(1,g),g)}):
                    for z in sorted({0,q+l,l,max(0,l-1),rng.randint(0,q+l)}):
                        sharp+=test(q,g,l,e,b,z)
                        count+=1
    print(count,"width and derivative bounds,",sharp,"equalities in the relaxed last estimate")
    for t in (1000,1200,10000,10**9):
        b=6*t**3
        g=t**3
        M=b+g
        assert b%2==g%2==0
        assert cutoff(M)<=30*t*t and 5*g+360*t*t+26<=b
        test(2,g,1,0,b,2)
        assert (2*b+g)+(b-5)*b+(b-g)==(b-2)*b
        print("b",b,"M",M,"U",cutoff(M))
        b=5*t**3+400*t*t
        test(2,g,1,0,b,2)
        assert 5*(b+g)<6*b and cutoff(b+g)<=30*t**2
        assert (2*b+g)+(b-5)*b+(b-g)==(b-2)*b
        print("approaching 6/5, b",b,"M",b+g,"U",cutoff(b+g))
    cases=0
    for _ in range(20000):
        q=rng.randint(1,10**6)
        n=rng.randint(205*q,10**10)
        b=n**3
        M=b+(b-204*q*n*n)//5
        e=rng.randrange(13*q)
        g=M-b+e
        if g<0: continue
        assert 5*(M-b)+204*q*n*n<=b
        assert b>=5*g+3*even_up(q+1)*cutoff(M)+13*q
        assert b>=5*g+8*(q+1)+1
        cases+=1
    print(cases,"simultaneous finite implications at cube widths")
    # The first 14 terms give exp(5)>408/5. For y=800 use exp(120)>2^120.
    assert 5*sum(Fraction(5**i,factorial(i)) for i in range(14))>408
    assert 2**120>4*800**2+2
    print("large-gap endpoint comparisons verified")
