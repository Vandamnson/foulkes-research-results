"""Group size, remaining character, finite widths and the third-row family."""
from random import Random
assert __debug__


def even(t): return t+t%2


def check(g,d,e,r):
    p=g+d-e
    ell=g+p
    assert g>=1 and p>=0 and d>=2 and 0<=e<13*(d-1)
    assert g<=r<=ell
    m=min(g,p)//(4*d)*(4*d)
    amount=0
    if m:
        R=even(max(r,m+d))
        l=even(d+1)
        assert R>=r and R-m>=d and (R-m)%2==0
        amount=2*m+R+2*l
        assert amount==R-m+2*m-m//d+(d+1)*m//d+2*l
        assert amount%2==0 and amount<=2*m+r+3*d+5
    a=g-m
    h=p-m
    k=a+h
    assert a<=4*d-1+max(0,e-d) and a<16*d and h>=0
    rest=even(5*a+8*d+2-e)-1
    cap=rest+1-even(d)-even(max(d,a+1))
    if d%2:
        tags=(-k)%d
        c0=2*k+1+d+2*tags
        assert c0<=4*a+5*d-2*e-1
    else:
        delta=(d*k-2*a)%(2*d)
        s=1+(2*a+delta)//d
        assert (2*a+delta)%d==0
        c0=k+1+d+(d-1)*s
        assert c0<=4*a+5*d-e-3
    assert cap>=4*a+6*d-e and cap-1>=k+max(2*d-1,k)
    assert cap-c0>=even(d) and (cap-c0)%2==0
    lower=amount+5*a+8*d+1-e
    assert lower<=ell+r+3*a+10*d+6<=ell+r+64*d
    if e==0 and not g%(4*d) and r==p: assert lower<=3*g+12*d+6
    return ell+r+64*d-lower


if __name__=="__main__":
    count=0
    margins=[]
    for d in range(2,16):
        for g in range(1,12*d+2):
            for e in range(min(13*(d-1),g+d+1)):
                p=g+d-e
                for r in sorted({g,g+min(1,p),g+p//2,g+p}):
                    margins.append(check(g,d,e,r))
                    count+=1
    print("small and rounding tests",count,"minimum margin",min(margins))
    rng=Random(5074)
    for _ in range(20000):
        d=rng.randint(2,10**6)
        g=rng.randint(1,10**22)
        e=rng.randint(0,min(g+d,13*(d-1)-1))
        check(g,d,e,rng.randint(g,2*g+d-e))
    print("20000 additional width checks")
    for d in (2,3,4,12,171,10**7):
        g=4*d**3
        p=g+d
        b=3*g+12*d+7
        a=b+1-d
        check(g,d,0,p)
        assert a>=g+2*p+1 and b%2
        theta=g+d+2+2*(g-1)+d
        sigma=g+1+g+p-1
        assert (a-1)*(b+1)+theta-sigma==a*b
        assert 3*(b+g)<4*b
        print("example d",d,"b",b,"M",b+g,"lengths",g+p,p)
