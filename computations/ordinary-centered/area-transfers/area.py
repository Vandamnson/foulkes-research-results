"""Integer arithmetic at the bounds of the two-transfer construction."""
from collections import Counter
from math import isqrt
from random import Random

assert __debug__
rnd=Random(2026123002)
count=Counter()


def ceiling(x,y):
    return -(-x//y)


def select(lo,hi):
    assert lo<=hi
    return sorted({lo,hi,rnd.randint(lo,hi)})


def criterion(M,H,r,m,y):
    R=H+r
    assert 2<=r<=y<=M-H and H<r
    assert (2*R-r-1)*(R+m-2)+2*(R-1)*(y-1)<(r-1)*M


def check(a,D0,E):
    d=a+D0+E
    M=a+D0
    c=ceiling(640*d,a)
    B=D0+max(D0,c)
    L=a//32
    P=d//(c+1)
    D=L//4
    assert c>=640 and E>=256*B*B and L>=5120*B
    h=2*D0
    assert h<=B and c<=L//4 and P*20<=L
    assert 2*(P+1)*(c+1)<=(L-P-h-2)*c
    assert 5*P<=D and 32*P*D<(D-P)*(3*L-16-8*P)
    assert 144*49+16*(B+1)<49*B
    assert E-16*B>=255*B*B
    count["parameter sets"]+=1
    G=rnd.choice([1,D0,rnd.randint(1,D0)])
    for u in select(0,G-1):
        N=a+u+1
        i=a+G-u
        H=M-i
        delta=i-N
        assert max(H,abs(delta))<D0
        for ell in select(B+1,L-1):
            criterion(M,H,ell+delta,P,4*L-1+delta)
            assert ell+delta>c
            count["ordinary"]+=1
        for ell in select(1,B):
            for k in select(0,16*B-1)+select(16*B,4*L-1-ell):
                if k>=16*B:
                    lo=ceiling(2*k,5)
                    hi=9*k//20
                    assert (hi-lo+1)*21>=k and 9*k*k>=2100*B*B
                else:
                    lo,hi=64*B,96*B
                    assert hi-lo+1-B>=31*B
                for p in select(lo,hi):
                    if k<16*B:
                        sigma=p//8
                        kp=k+sigma
                        assert 255*B-2*p-sigma>=51*B>k
                    else:
                        kp=k-2*p
                        assert kp>=B and 100*p>=40*k
                    assert 5*p>=32*B and 3*p<=25*kp and 2*kp<=p
                    ep=ell+p+1
                    t=N-ep
                    r=i-t
                    assert t>0 and 5*B<r<2*L and 23*p<=25*r<=31*p
                    assert 2*B*c+4*p<=(p-h-1)*c
                    r1=r//4
                    r2=r-r1
                    zlo=ceiling(4*r,5)
                    zhi=83*r//100
                    assert 40*(zhi-zlo+1)>=p
                    for z in select(zlo,zhi):
                        x=r+kp-z
                        assert c<r1<=x and 4*x<3*r<4*z and c<r2<=z<r
                        assert r1+r2==r and x+z-r1-r2==kp
                        criterion(M,H,r1,P,x)
                        criterion(M,H+r1,r2,P,5*L)
                        count["from an old site" if k<16*B else "from linears"]+=1


for _ in range(768):
    a=rnd.choice((2**32,2**32+31,2**43,rnd.randint(2**32,2**72)))
    E=rnd.choice((2**31,a*a//2**31,rnd.randint(2**31,a*a//2**31)))
    D0=rnd.choice((1,2,isqrt(E)//32,rnd.randint(1,isqrt(E)//32)))
    d=a+D0+E
    assert 1024*D0*D0<=E and 12*(d//(a//128+1))<=a//32
    check(a,D0,E)

for D0 in (1,2,640,641,642,643,2047,10**12):
    B=D0+max(D0,641)
    E=256*B*B
    a=640*(D0+E)
    assert ceiling(640*(a+D0+E),a)==641
    check(a,D0,E)
    count["at equality in (1)"]+=1

for key,value in sorted(count.items()):
    print(key,value)
