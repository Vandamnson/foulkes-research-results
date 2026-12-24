"""Formal scalar power series for the unshifted-to-gain quotient in (25)."""
from fractions import Fraction as F
from collections import Counter
from math import factorial
from itertools import product
assert __debug__
M=18
one=(F(1),)+(F(0),)*M


def mul(a,b):
    return tuple(sum(a[j]*b[i-j] for j in range(i+1)) for i in range(M+1))


def geometric(t):
    return tuple(t**i for i in range(M+1))


def exponential(t):
    return tuple(t**i/factorial(i) for i in range(M+1))


def scalar(x,d,shift):
    # Formal logarithm followed by the differential equation U'=U(log U)'.
    log=[F(0),-shift/x]
    for j in range(2,M+1):
        log.append((sum(x**(i*j) for i in range(d+1))-shift)/(j*x**(shift*j)))
    u=[F(1)]
    for i in range(1,M+1):
        u.append(sum(j*log[j]*u[i-j] for j in range(1,i+1))/i)
    return tuple(u)


def check(x,d,n,data):
    un=scalar(x,d,0)
    gain=scalar(x,d,1)
    H=sum(x**i for i in range(d+1))
    A=(1/x-1)*H
    quotient=mul(geometric(x**d),exponential(A))
    assert mul(gain,quotient)==un
    wrong=mul(gain,mul(geometric(x**d),exponential(-A)))
    data["formal coefficients"]+=M+1
    data["wrong scalar sign changes coefficient"]+=sum(i!=j for i,j in zip(wrong,un))
    assert wrong[1]!=un[1]
    # At fixed l include the shift of the inverse monomial. Move the count
    # monomial to the unshifted side before comparing the wanted coefficients.
    for l in range(n):
        # A nonconstant signed marked factor in Z of bounded degree.
        b=tuple(F((-1)**i*(l+i+1),i+1) if i<=7 else F(0) for i in range(M+1))
        shifted_b=tuple(v/x**i for i,v in enumerate(b))
        unmarked=mul(un,b)
        mixed=mul(gain,shifted_b)
        left=mul(unmarked,shifted_b)
        right=mul(mul(mixed,b),quotient)
        assert left==right
        target=n-1-l
        # The shifted fixed factors and spatial inverse give x^(n-l).
        B=n*n
        unshifted=x**(-B)*left[target]
        tilted=x**(n-B)*x**(-l)*right[target]
        corrected=tilted*x**(l-n)
        assert corrected==unshifted
        data["wrong spatial orientation changes value"]+=int(tilted*x**(n-l)!=unshifted)
        data["fixed index comparisons"]+=1
        data["nonzero fixed index comparisons"]+=int(corrected!=0)


def main():
    data=Counter()
    for x,d,n in product((F(2,5),F(7,9),F(99,100),F(-2,3)),(1,3,7,12),(3,6,11,16)):
        check(x,d,n,data)
    for key in sorted(data):
        print(key,data[key])
    assert min(data.values())>0


if __name__=="__main__":
    main()
