"""Two-box series, the transition scale, and an independent positive-site count."""
from math import exp,log,pi,sqrt
from example import times_1_minus, divide_1_minus, unrestricted, plethysm, tables


def pair(K,a):
    # Compute I and J in degree K. The auxiliary series may start at -2.
    P = [1]+[0]*(K+2)
    for i in range(1,a-2):
        divide_1_minus(P,i)
    I = sum(P[K::-2])
    for i in (a-2,a-1):
        divide_1_minus(P,i)
    for i in range(a,2*a-1):
        times_1_minus(P,i)
    # P is now G_{a-1,a-1}.
    T = P.copy()
    times_1_minus(T,a)
    divide_1_minus(T,2)
    times_1_minus(P,2*a-1)
    divide_1_minus(P,a)
    # P is now G_{a,a-1}.
    J = T[K+2]-P[K+2]
    if K+1>=a:
        J -= T[K+1-a]-P[K+1-a]
    times_1_minus(P,2*a)
    divide_1_minus(P,a+1)
    J += P[K+1]-P[K]
    return I,J


def check():
    cases = 0
    for a in range(5,26):
        last = (a*a-2)//2
        U = unrestricted(a-1,last)
        T = tables(a+1,a,1,last+1)
        for B in range(a+1,last+1):
            K = B-a-1
            assert pair(K,a)==(U[K],plethysm(T,B))
            cases += 1
    print("exact two-box series cross-checks",cases)


def diagnostic():
    largest = 4096
    P = [1]+[0]*largest
    for i in range(1,largest+1):
        divide_1_minus(P,i)
    print("K a xi scaled_difference leading_expression")
    for K in (256,1024,4096):
        h = sqrt(6*K)/pi
        for v in (16,4,1):
            a = round(h*(3*log(h)-log(v)))
            assert 2*(a+1+K)+2<=a*a
            I,J=pair(K,a)
            xi = h**3*exp(-a/h)
            print(K,a,"%.6f %.6f %.6f"%(xi,h*((J-I)/P[K]),1-xi/2))


if __name__=="__main__":
    assert __debug__
    check()
    diagnostic()
