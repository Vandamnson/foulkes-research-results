"""The two linear bounds, their crossing, and the full finite allowances."""
from random import Random
assert __debug__


def ceil_root(x):
    a,b=0,1
    while b**3<x: b*=2
    while a+1<b:
        c=(a+b)//2
        if c**3<x: a=c
        else: b=c
    return b


def arithmetic():
    total=ties=0
    for g in range(150):
        for l in range(g+1):
            threshold=(225*g)//19-5*g-10*l
            for E in sorted(set([0,1,g,max(0,threshold),max(0,threshold+1)])):
                first=19*(5*g+10*l+E)<=225*g
                if first:
                    assert 19*l<=13*g
                    assert 19*(g+4*l)<=(19+52)*g
                    for z in range(l+1):
                        p=min(3*g+3*l-z,2*g+4*l+2*z+E)
                        assert 3*p<=8*g+10*l+E and 19*(p-g)<=75*g
                else:
                    assert 19*(6*g-3*l-E)<=75*g
                v=min(5*g+10*l+E,3*(6*g-3*l-E))
                if 19*v==225*g:
                    ties+=1
                    assert E==0 and 19*l==13*g
                total+=1
    print("linear tests",total,"integer ties",ties)


def finite(q,g,b,e,E,l):
    d=q+1
    M=b+g-e
    U=ceil_root(512*M*M)
    m=d+d%2
    k=(M-E)//2
    assert b%2==0 and 19*(b-256*d*d*U-13*q)>=75*g
    assert M>0 and M>256*d*d*U and M>4*g+2*m*U and b>=3*g+12*m
    assert M**1> (2048*d*d)**3 and U>=d
    assert M//U<k<=M//2 and 2*k==M-E
    if 19*(5*g+10*l+E)<=225*g:
        p=d+l
        assert b-p-(g-e+2*p-2)>=l
        assert 3*b>3*(e+d*U+6*d)+5*g+10*l+E
        s=2*m+k%m
        assert k-s>=2*s and b-k-s>=12*q+2*m and (b-k-s)%2==0
        assert k+g<=b-2*s
        return 1
    y=max(0,g-l+1)
    R=2*d*((y+2*q-1)//(2*q)+1+(g+2*d-1)//(2*d))
    n=b-R
    c=b-q*R//d
    assert 2*R<=2*g+3*(g-l)+14*d
    assert n-k>=64*d*d*U and c%2==0 and d*c==q*n+b
    assert n-k>d*(U-1)+2*d
    return 0


if __name__=='__main__':
    arithmetic()
    rng=Random(12012)
    count=0
    first=0
    for _ in range(18000):
        q=rng.randint(2,120)
        d=q+1
        g=rng.randint(1,10**6)*(4096*d*d)**3
        e=rng.randrange(13*q)
        b=(75*g+18)//19+13*q
        while True:
            B=(75*g+18)//19+13*q+256*d*d*ceil_root(512*(b+g-e)**2)
            B+=B%2
            if B<=b: break
            b=B
        E=rng.choice([0,rng.randrange(2*g)])
        E+=(b+g-e-E)%2
        first+=finite(q,g,b,e,E,rng.randint(1,g))
        count+=1
    assert 0<first<count
    print("near finite threshold",count,"class sizes",first,count-first)
