"""Check the simple bound, the two-parameter family and exclusion of the earlier test."""
from math import comb
from fractions import Fraction as Q
from cost import F,D,threshold
assert __debug__


def area(a,g,L,t):
    assert L>=2 and 1<=g<=L*L and a>=16*L*L
    assert g+2*L*(L+1)<=t<=a//4
    assert L+g<a and min(t-(L+1)**2,g*t-(L+g)**2)>0
    q=g+D(L,g)
    d=a+g-t
    assert 16*g*L*L<=a*a and q<=Q(5*L*L,2) and d>=Q(3*a,4)
    K,s=threshold(d,q)
    assert 1<=K<=a and s>Q(d*(d-q),2*q)>=Q(57*a*a,640*L*L)>Q(a*a,12*L*L)
    return K,s


def family(L,J,g):
    assert L>=17 and J>=17
    a=64*L*L*J
    b=a+g
    m=a-L
    t=a//4
    S=a*J
    K,limit=area(a,g,L,t)
    first=a*b-(m-1)*t-S
    second=t+S
    assert first>=second>a+1 and m>=2 and m+L==a
    assert first+second+(m-2)*t==a*b
    assert S==Q(a*a,64*L*L)<Q(a*a,12*L*L)<limit
    n=a//8
    r=4*J-2
    assert t%2==r%2==0 and 4*n<=m and 2*(n+1)<=a
    assert t+r+4*n<=b and t+2*n*r+4*n==second
    pad=a*(b-4*n)-m*t-4*n*r
    assert pad>=0 and t+2*n*r+4*n*(a-1)+pad==first

    # Bounds uniform in the old cut, missing-row parameter M, and prefix k.
    # If M<L its first test at M+1 has bottom sum 0. Otherwise the
    # second prefix bound forces k>=J. This yields the next inequality.
    assert second-a>(J-1)*(a+1)
    assert 4*min(J,L)*L*L*(J-1)>=a

    # Check the old formulas directly at the least possible M,k.
    c=L*(L+1)
    oldD=2*c+L
    oldB=2*oldD*(J-1)+c+L
    oldA=min(J,L)*(oldB+1)
    assert oldA>4*min(J,L)*L*L*(J-1)>=a
    return a,b,first,second,t,m-2,n+1,K,limit


if __name__=="__main__":
    n=0
    for L in range(2,401):
        for g in sorted({1,2,L,L*L//2,L*L-1,L*L}):
            for a in [16*L*L,16*L*L+1,64*L**3]:
                for t in sorted({g+2*L*(L+1),a//4}):
                    area(a,g,L,t)
                    n+=1
    print("area parameters",n)
    n=0
    for L in range(17,501):
        for J in sorted({17,18,L,2*L,100000}):
            for g in sorted({1,L,L*L//2,L*L}):
                family(L,J,g)
                n+=1
    print("family parameters",n)
    for L,J,g in [(17,17,1),(17,17,289),(30,400,900),(100,100,1)]:
        print("L J g",L,J,g,"a b first second t repeats copies K threshold")
        print(*family(L,J,g))
