"""Exact cycle bounds for a Gaussian polynomial and a central cancellation diagnostic."""
from fractions import Fraction as F
from math import comb,prod
from local import classes
assert __debug__

def parity():
    # At q=-1, h_A[1+...+q^B] counts with sign. Compare the cycle expansion
    # and the majorant retaining the number of fixed points.
    tests=0
    for A in range(2,17):
        for B in [A,2*A+1,A**4+1,A**9+2,10**48+1,10**90]:
            M=B+1
            value=F(0)
            for rho,z in classes(A):
                value+=F(prod(M if k%2==0 else M%2 for k in rho),z)
            expected=0 if A%2 and B%2 else comb((A+B)//2,A//2)
            assert value==expected
            # This is the bound prior to replacing the fixed-point ratio by 1-c.
            major=sum(F((M%2)**(A-j)*A**j,M**(A-j+(j//2))) for j in range(A+1))
            assert value/comb(A+B,A)<=major
            tests+=1
    print("exact q=-1 evaluations",tests,"including widths up to 10^90")

def center():
    # For p=2 the cross-corrected total at q=1, denoted A_n(1) in the proof.
    # Derive it directly by counting two transverse letters.
    def value(a,n):
        return ((a-1)*comb(a+n-1,a)
                +comb(a+1,2)*comb(a+n-2,a)
                -2*a*comb(a+n-1,a)+comb(a+n,a))
    def delta(a,n):return value(a,n)-value(n,a)
    for a in (8,16,32,64,128):
        for b in (a+1,2*a,10*a,a**4):
            total=delta(a,b)
            inc=total-delta(a,b-1)
            assert total>0 and inc>0
            if b>=2*a:
                ratio=F(inc*(a+b),total*a)
                assert 1<=ratio<=2
        print("a",a,"relative centered step at b=a^4, units a/(a+b)","%.7f"%float(ratio))
    # Sizes are too large for the binomial itself. Cancel it first.
    def reduced(a,b):
        m=a+b
        return F(-(a+1)*b,m)+F(a*(a+1)*b*(b-1),2*m*(m-1))+1
    for a in (9,23,70,128):
        b=10**140
        total=reduced(a,b)-reduced(b,a)
        old=F(b,a+b)*(reduced(a,b-1)-reduced(b-1,a))
        assert total>old>0
        assert F(1,2)<(total-old)/total*F(a+b,a)<2
    print("exact normalized centered steps at order 10^140",4)

if __name__=="__main__":
    parity()
    center()
