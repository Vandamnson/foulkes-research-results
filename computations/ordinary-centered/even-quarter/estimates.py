"""Check the inequalities for both branches at sufficient even widths."""
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'missing-columns'))
from splits import cutoff
assert __debug__


def ceil(a,b): return (a+b-1)//b


def width(q,g,e):
    # Return a sufficient width beside a failing one. No assumption
    # of monotonicity at discontinuities of the ceiling.
    d=q+1
    def good(b): return b>=4*g+256*d*d*cutoff(b+g-e)+13*q
    lo=2*ceil(4*g+13*q,2)
    hi=2*lo
    while not good(hi): hi*=2
    while hi-lo>=4:
        x=2*((lo+hi)//4)
        if good(x): hi=x
        else: lo=x
    assert good(hi) and not good(hi-2)
    return hi


def test(b,q,g,e,l):
    assert not b%2 and q>=2 and e<13*q
    d=q+1
    M=b+g-e
    U=cutoff(M)
    m=2*ceil(d,2)
    assert b>=4*g+256*d*d*U+13*q
    assert M>5*g+256*d*d*U and U>=max(d,e)
    assert M>(2048*d*d)**3
    assert b>=4*g+2*m and M//2+2*m<=b
    if 3*l<=2*g:
        p=d+l
        assert b-p-(g-e+2*p-2)>=l
        for z in {0,d-1,l,max(l-1,0),p-1}:
            h=min(z,l)
            free=2*(g-e-1+p+z)
            J=g+l-h-max(h-d,0)
            assert J+free<=3*g-2*e+3*l+5*d-4
        assert d*(U-1)+3*g-2*e+3*l+5*d-4<M
        assert (2*m+1)*(U-1)+4*g<M
        assert 3*g<=b-(g+m-1)-m
    if 3*l>=2*g:
        s=g-l+1 if g else 0
        A=2*d*ceil(s,2*q)
        B=2*d
        C=2*d*ceil(g,2*d)
        R=A+B+C
        assert q*A>=s*d and C>=g
        assert 2*R<=3*g+14*d
        c=b-q*(R//d)
        n=b-R
        assert c%2==0 and d*c==q*n+b
        assert 2*n-M>=b-4*g-14*d>=128*d*d*U
        assert 2*n-M>d*(U-1)+4*d-4
        for km in {0,g,min(l,g)}:
            vm=2*km
            assert 2*(n-km)-(M-vm)>=128*d*d*U
    return int(3*l<=2*g),int(3*l>=2*g)


if __name__=="__main__":
    rng=Random(4269)
    few=many=both=0
    for q in (2,3,4,5,9,25,131,5271):
        for g in (0,1,2,3,6,93,10**7,10**20,3*10**42):
            for e in (0,1,q,13*q-1):
                b=width(q,g,e)
                for l in sorted({min(1,g),g,max(min(1,g),2*g//3),ceil(2*g,3),
                                 min(g,1+2*g//3),rng.randint(min(1,g),g)}):
                    a1,a2=test(b,q,g,e,l)
                    few+=a1
                    many+=a2
                    both+=a1*a2
    print("sufficient width tests, short-row count small",few,"large",many,"both",both)
    for t in (100000,1000000,10**10,10**20):
        g=t**3
        b=4*g+100000*t**2
        a=b-2
        M=b+g
        assert g%2==0 and M<=6*t**3 and cutoff(M)<=27*t*t
        assert 2*b+g+(a-3)*b+(b-g)==a*b
        assert 2*b+g*(b+1)+(a-2*g-2)*b+g*(b-1)==a*b
        assert 2*(g+1)<=a and b-g<=a and b-g-2>=0
        assert 4*M<5*b and 5*M>=6*b
        test(b,2,g,0,1)
        test(b,2,g,0,g)
        print("examples b",b,"M",M,"cutoff",cutoff(M))
