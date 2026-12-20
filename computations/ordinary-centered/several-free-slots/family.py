"""Integer checks for the family and the uniform losses used in the proof."""
from math import comb
assert __debug__


def parameters(L,J):
    D=L*(L+1)
    a=2*D*(2*J+L+2)
    g=a//(2*L)
    b=a+g
    h=a-L
    t=g+2*D
    d=b-t
    k=2*J
    A=d-L*(g+D)
    S=D*J*(2*J-1)
    cutoff=k*(A+1)-D*comb(k+1,2)
    assert a>=36*L and 2*L*g==a and t%2==0
    assert h>=3 and g+L<a and 1<=k<=h and k*D==A
    assert cutoff==S+2*J
    # The column condition is concave in the number of extra rows.
    for r in {1,g}:
        assert t*r>(L+r)**2
    if g<10000:
        assert all(t*r>(L+r)**2 for r in range(1,g+1))
    first=a*b-(h-1)*t-S
    second=t+S
    assert first>=second>=t
    # Initial minor, disjoint binary brackets, padding, binary factors.
    c=D*(2*J-1)-2
    assert 2*J<=h and c>0 and c%2==0
    assert b>=t+c+2*J
    pad=a*(b-2*J)-h*t-2*J*c
    assert first==t+J*c+pad+2*J*(a-1)
    assert second==t+J*c+2*J
    copies=J//2+1
    assert len({i*(a-i) for i in range(1,copies+1)})==copies
    # Prior prefix bound even if the cost is reduced to g alone.
    j=(b+1)//g
    old=j*(b+1)-g*comb(j+1,2)
    assert old==max(x*(b+1)-g*comb(x+1,2) for x in range(1,j+4))
    if J>=4*L:
        assert second>old
    return (a,b,h,t,first,second,S,cutoff,copies,old)


def uniform():
    checked=0
    for L in range(1,15):
        D=L*(L+1)
        for g in (1,2,3,L,L+1,L*L,3*D+1):
            for k in range(1,32):
                d=L*(g+D)+k*D
                A=d-L*(g+D)
                H=k*(A+1)-D*comb(k+1,2)
                for m in range(L+1):
                    P=m*(m+1)
                    # Remove r+g products of U, with initial degree m.
                    assert d-P-g+1>=m+k
                    assert k*(d-P-g+1-m)-comb(k,2)-m>=H
                    if m:
                        # Clear the auxiliary direction at cost P.
                        assert d-m>=k*P
                        assert k*(d-m+1)-P*comb(k+1,2)>=H
                        # Couple the marked and ordinary donors.
                        assert d-m*(g+P)>=k*P
                        assert k*(d+1-m*(g+P))-P*comb(k+1,2)>=H
                    checked+=1
    return checked


if __name__=="__main__":
    print("uniform parameter checks",uniform())
    for L in range(2,22):
        for J in range(2,101):
            parameters(L,J)
    print("family parameter pairs",20*99)
    print("L J : a b height t first second residual cutoff copies previous")
    for L,J in [(2,2),(2,8),(2,16),(3,12),(5,20),(10,40),(20,80),(30,27000)]:
        print(L,J,":",*parameters(L,J))
