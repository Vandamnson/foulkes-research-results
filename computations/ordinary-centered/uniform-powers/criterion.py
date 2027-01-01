"""Endpoint arithmetic for the all-height criterion and its propagation."""


def step(a,q,D,l,d):
    N = a-1
    E = N-q
    K = E+D
    H = d+3*D-3
    assert q>=D>=2 and E>=max(2**18,9*D)
    assert H<=min(9*K//10,2*(N-l-1))
    p = l+1+(H+1)//2
    f = K//5
    assert D+1<=p<=N and l+2<p
    assert l>f or p+f+1<=E
    assert a*(E-1)+2*q-2*K-2>=0
    assert K-f-2<=9*K//10
    assert N>=K


def check(E,q,D,l,d):
    a = E+q+1
    K = E+D
    count = 0
    for h in sorted({0,1,D//2,D-2,D-1,D,K}):
        if D-h<=1:
            assert K-h+q<=a
        else:
            step(a,q,D-h,l,d)
        count += 1
    return count


if __name__=='__main__':
    assert __debug__
    n = t = edge = 0
    for a in range(524289,760001):
        N = a-1
        for q in {N//2,N//2-1,N//3}:
            E = N-q
            D = E//17
            B = 2*a+D-q
            K = E+D
            assert 17*B+18*q<=35*a-1<17*(B+1)+18*q
            l = q+K//2
            d = (q*l)//(N-1)
            assert B+2*q<=a+2*(l+1)
            assert 2*l<=K+2*q
            step(a,q,D,l,d)
            edge += (l+1+(d+3*D-2)//2==N)
            n += 1
    print("all-height endpoints, including full grids",n,edge)
    for E in (2**18,2**18+1,10**6,10**9):
        for D in (2,3,4,5,E//17,E//9):
            for q in sorted({D,D+1,2*D,E,E+1,2*E,20*E,E**2}):
                N = E+q
                K = E+D
                f = K//5
                for l in (1,f,f+1,K//2+q,N-2):
                    # Use the largest possible d below both limits
                    # and the largest supported rectangular area.
                    d = min(9*K//10,2*(N-l-1))-3*D+3
                    if d>=0:
                        t += check(E,q,D,l,min(d,q*l//(N-1)))
    print("tested steps",t)

    edge = 0
    for E in range(2**18,2**18+40000):
        D = E//9
        K = E+D
        for q in (D,2*K//3,2*K//3-1):
            l = K//2+q
            d = q*l//(E+q-1)
            assert 3*q<=2*K and 5*(d+3*D-3)<4*K-10
            step(E+q+1,q,D,l,d)
            edge += 1
    print("additional third-row endpoints",edge)
