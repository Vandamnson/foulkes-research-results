"""Independent checks of the normalized generating functions and §9 examples."""
import cmath
import math
from fractions import Fraction as Q
from itertools import product
from math import comb, prod, factorial


def check_log():
    # Independently evaluate the determinant, without truncating its log.
    # The unitary is an orthogonal conjugate of a diagonal of two phases.
    # This is a floating point test with an explicit absolute tolerance.
    tests = small = noncommuting = 0
    for e, x, y, c, u, v in product((-1,1), (.0099,.007,.00012),
                                     (.0095,.008,.0003), (0,.2,.5,.91,1),
                                     (-3,-.9,-.1,-.013,.041,.07,1.1,2.2),
                                     (-2.8,-.03,.017,.1,.6,2.1)):
        p, q = cmath.exp(1j*u), cmath.exp(1j*v)
        a = c*p+(1-c)*q
        d = (1-c)*p+c*q
        det = 1-e*(x*a+y*d)+x*y*p*q
        psi = (det / ((1-e*x)*(1-e*y)))**(-e)
        err = x*(1-a.real) + y*(1-d.real)
        assert abs(math.log(abs(psi))+err) <= .05*err+1e-14
        tests += 1
        noncommuting += int(0<c<1)
        if max(abs(u), abs(v))<=.1:
            lin = (x/(1-e*x)*(c*u+(1-c)*v)+
                   y/(1-e*y)*((1-c)*u+c*v))
            assert abs(cmath.phase(psi)-lin)<=max(abs(u),abs(v))*err+1e-14
            small += 1
    print("log modulus, noncommuting, central argument",tests,noncommuting,small)


def check_coefficients():
    total = 0
    for e, n in product((-1,1),range(2,9)):
        levels = [(Q(i+1,100*n+1), e*(-1)**(i%3)) for i in range(n)]
        f = [1]+[0]*16
        for x, t in levels:
            for j in (range(1,17) if t>0 else range(16,0,-1)):
                f[j] += x*f[j-1]
        traces = [sum(t**(p-1)*x**p for x,t in levels) for p in range(1,17)]
        for j in range(1,17):
            assert j*f[j] == sum(f[j-l-1]*traces[l] for l in range(j))
            total += 1
        xi = prod((1-t*x)**(-t) for x,t in levels)
        assert 0<=xi-sum(f)<Q(1,10**25)
    print("power coefficients by direct occupations and log derivative",total)


def check_constants():
    d = Q(1,100)
    assert (1-d)**(-2)-1<Q(5,100)
    assert 3*(1+d)/(1-d)**3/6<1
    assert Q(99,100)*Q(328,1000)/4 >= Q(1,13)
    assert Q(1,2)*Q(328,1000)*Q(99,101)>Q(1,7)
    assert Q(10**18, 2048*(2*10**5)**2)>=10000
    assert (8+2+(12/Q(95,100)+8)*100)/200000<Q(12,1000)
    base = Q(84,100)
    upper = sum(base**i/factorial(i) for i in range(15))+2*base**15/factorial(15)
    assert Q(1415,1000)**2>2
    assert (Q(415,1000)+Q(1,99))*upper<1
    for g in (2,3):
        assert (Q(9,7*3**g)+Q(1,99))*upper**g<1
    assert Q(1,100)**4 < Q(48,100)**25
    assert Q(9,7)*(upper/3)**4+Q(48,99) < Q(95,100)
    assert Q(84,100)*Q(989,1000)-Q(11,1000)>Q(8,10)
    assert (16-Q(4,3))**2>=Q(16,3)**2*(Q(202,100)**2+3)
    assert (Q(146,144))**100>2 and 146*256<=40000
    for g in range(1, 1001):
        N = comb(2*g-1,g)
        assert N>=3**(g-1)
        assert 18*comb(2*g-2,g-1)*comb(2*g,g+1) >= 16*N*N
    print("trace, phase, quarter-product and gap constants through g = 1000")


def examples():
    tests = 0
    for u in (256,320,512,1000,2000):
        for e,g,old in product(range(2), (1,u//2,u), range(2)):
            a = 2**(3*u//2)+e
            b = a if old else a+g
            m = 3*u if old else 3*u+g
            # Upper bound for a^(1/3), including the parity perturbation.
            h = 2**(u//2)+1
            C = m*m*(2*b).bit_length()
            assert 8*10**18*m*m*C*(C+2*h)**2 <= b
            s=2*u+g
            v, odd = divmod(a-s,2)
            assert u*(a+s)+2*u*v+odd*u == a*2*u
            assert u+v+1+2*h<a and 2*h<v
            assert Q(v-h,b)>Q(1,3) and Q(v+1+h,b)<Q(51,100)
            assert Q(a+s-2*h,b)>Q(1,2) and Q(a+s+2*h,b)<Q(102,100)
            A = 32*Q(51,100)**(2*u)*Q(2,5)**(0 if old else g)
            assert b*A<=Q(1,128)
            if not old:
                assert Q(101,100)*b*A*Q(272,100)**g<=1
                assert b*b*Q(51,100)**s>1
            tests += 1
    print("growing mixed examples, both orders and parities",tests)


if __name__ == "__main__":
    check_log()
    check_coefficients()
    check_constants()
    examples()
