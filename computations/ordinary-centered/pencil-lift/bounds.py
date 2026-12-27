"""List counts, rounding, determinant exponents and the two site inequalities."""
from math import isqrt
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'binary-brackets'))
from budget import lists
assert __debug__


def ceilroot(x): return 0 if x==0 else 1+isqrt(x-1)
def even(x): return x+x%2
def width(d,g): return even(4*g+ceilroot(81*d*g)+20*d)+1


def estimates(d,g,e,ell,k,km,n,vp,L,u,w,m,j):
    v=g+ell+d-e
    x=k-ell
    xm=km-ell
    y=g-n
    R=v-2*k+n
    assert min(x,xm,y,R,w,u)>=0
    assert m+xm+y<=2*g and n<=g-xm and km+vp+L<=v+g and km+vp<=v
    D=2*x+y+R
    assert ell==2*g+d-e-D and v==3*g+2*d-2*e-D
    assert k==2*g+d-e-x-y-R
    U=4*d+ceilroot(d*g)
    assert 0<=m<=n and m%(4*d)==0 and j*U<=g
    F=xm+y
    W=1+F+U+4*d*j
    r=even(d+1)
    na=even(W)
    b=width(d,g)
    assert b%2 and (b-4*g-20*d-1)**2>=81*d*g
    assert b>=4*g+8*d-F+2*r*j+r+na
    assert b>=4*g+13*d+5
    assert b-2*m-2*r*j-r-na>0
    star=b-2*m-2*r*j-r-na
    kp=k-m
    assert kp-u<=g-m and w<=g-m
    if d%2:
        raw=(d-1)*kp+2*u
        tags=2*d
        Q=raw-raw%(2*d)
        J=Q//(2*d)+d-1
        assert J>=d-1>=(d+1)//2
        slots=3*d+m+kp-2*u+raw-Q
        assert slots==d*(kp+1)+m-Q+2*d
        assert slots>=2*d and slots%d==0
        N=tags+slots
        exponent=2*J+(d+1)*(slots//d)
        assert N<=7*d+2*g-k
    else:
        raw=d*kp-2*w
        tags=d
        Q=raw-raw%(2*d)
        J=Q//(2*d)+d//2
        slots=d+m+2*w+raw-Q
        assert slots==d*(kp+1)+m-Q and slots%d==0
        N=tags+(d-1)*(slots//d)
        exponent=2*J+d*(slots//d)
        assert N<=4*d+2*w+m
    assert exponent==kp+N+1+m//d and exponent%2==0
    assert 2*m+kp+N+d<=4*g+8*d-F
    assert star>=kp+N+d and (star-kp-N)%2==0
    assert star>=km-m+vp+max(2*d-1,L-m)
    assert star+1+m//d+na+r+2*m-m//d+2*r*j==b+1
    assert b+1-d>=v+g+1
    return min(star-kp-N-d,star-km+m-vp-max(2*d-1,L-m))


def check(d,g,e,ell,row,m=0,j=0):
    assert sum(s for t,s in row)==g+ell and sum(t for t,s in row)==g+ell+d-e
    k=len(row)
    km=sum(s>0 for t,s in row)
    n=sum(t==1 for t,s in row)
    vp=sum(t for t,s in row if not s)
    L=sum(min(s,t) for t,s in row)
    u=sum(t>s for t,s in row)
    w=sum(s==t+1 for t,s in row)-m
    return estimates(d,g,e,ell,k,km,n,vp,L,u,w,m,j)


if __name__=="__main__":
    count=0
    for d in range(2,8):
        margins=[]
        for g in range(4):
            for e in range(2*g+d+1):
                for ell in range(int(g>0),2*g+d-e+1):
                    for row in lists(g+ell,g+ell+d-e,ell):
                        margins.append(check(d,g,e,ell,row))
        print("dimension",d,"small lists",len(margins),"minimum slack",min(margins))
        count+=len(margins)
        lists.cache_clear()
    print("total small lists before highest-space extraction",count)
    rng=Random(47282)
    largest=0
    many=0
    for i in range(12000):
        d=rng.randint(2,200)
        g=rng.randint(1,10**rng.randint(3,14))
        # Start with g low factors, g+d high factors. Replace z pairs of
        # high factors by z pure factors, lowering ell by twice z.
        z=rng.randint(0,(g+d)//2)
        ell=2*g+d-2*z
        U=4*d+ceilroot(d*g)
        j=rng.randint(0,g//(U+1))
        if j:
            t=g//j
            m=j*(t//(4*d))*(4*d)
        else: m=0
        largest=max(largest,j)
        many+=j>1
        estimates(d,g,0,ell,2*g+d-z,ell,g,2*z,ell,g+d-z,g-m,m,j)
    print("12000 lists with pure variants, multiple groups",many,"largest group count",largest)
    for d in (2,3,4,7,17,201):
        g=10**8*d
        b=width(d,g)
        ell=2*g+d
        U=4*d+ceilroot(d*g)
        estimates(d,g,0,ell,ell,ell,g,0,ell,g+d,0,g,1)
        assert b<5*g and b>=4*g+3*d and g>U
        print("hook d",d,"g",g,"b",b,"M",b+g)

    from fractions import Fraction
    from math import factorial
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'missing-columns'))
    from splits import cutoff
    for _ in range(3000):
        q=rng.randrange(1,10**6)
        t=11400*q*q+rng.randrange(10**15)
        b=t**3
        M=b+(b-11400*q*q*t*t)//4
        assert 4*(M-b)+11400*q*q*t*t<=b
        g=M-b+13*q-1
        assert g>=0 and cutoff(M)<=11*t*t
        assert b>=4*g+256*(q+1)**2*cutoff(M)+13*q
        assert b>=4*g+ceilroot(81*(q+1)*g)+20*(q+1)+1
    print("3000 cube widths verified for the finite mass implication")
    assert sum(Fraction(10**j,factorial(j)) for j in range(16))>11400
    assert 2**120>4*800**2+2
    print("numerical exponential lower bounds verified")
