"""Gap-one example, divided differences at tied upper parameters and projection."""
from fractions import Fraction as Q
from math import comb, floor, lgamma, log, prod


def determinant(a):
    if not a:
        return Q(1)
    c = a[0][0]
    assert c > 0
    return c*determinant([[x-y[0]*z/c for x, z in zip(y[1:], a[0][1:])]
                          for y in a[1:]])


def H(D, s):
    return prod((D+j)/j for j in range(1, s))


def checks():
    pairs = samples = 0
    for s in range(3, 12):
        for h in range(1, s+1):
            gram = [[int(i == j)-Q(1, h) for j in range(h-1)] for i in range(h-1)]
            assert determinant(gram) == Q(1, h)
            samples += 1
        for D in range(1, 18):
            assert H(Q(D), s) == comb(D+s-1, s-1)
            # At all equal letters the log-Hessian on the first gauge
            # is scalar. Test it on e1-e2 by a direct weighted count.
            variance = sum((i-j)**2*comb(D-i-j+s-3, s-3)
                           for i in range(D+1) for j in range(D+1-i))
            assert Q(variance, 2*D*D*comb(D+s-1, s-1)) == Q(D+s, D*s*(s+1))
            pairs += 1
    print("Projection determinants, Hessian checks at ties:", samples, pairs)


def family(a):
    s, b = 4, a+1
    L = floor(a**(1/3)*log(a))
    c = a-L
    total = a*b-(a-s)*c
    u, v = divmod(total, s)
    alpha = tuple(u+int(i<v) for i in range(s))
    assert sum(alpha)+(a-s)*c == a*b and min(alpha) >= c
    Ds = []
    for n, d in ((a, b), (b, a)):
        N = n-s
        mu = Q((a-s)*c, N)
        D = d-mu
        Ds.append(D)
        assert D == Q(total-s*d, N)
        kappa = (a-s)*(c-mu)**2+(n-a)*mu**2+(a-s)*(n-a)*c
        assert kappa <= 2*a*a
        if n == a:
            assert kappa == 0 and D == L+1
        else:
            assert D == L+Q(c, N)
    gain = (lgamma(c+a-s+1)-lgamma(c+1)-lgamma(a-s+1))/a
    if a <= 4096:
        exact = prod(Q(c+j, j) for j in range(1, a-s+1))
        assert exact == comb(c+a-s, a-s)
        assert abs(log(int(exact))/a-gain) < 1e-10
    U = Q(prod(alpha[1:]), a**4)
    D = Ds[-1]
    return float(U), float(D**3/(6*b)), float(D)/a**0.5, gain


if __name__ == "__main__":
    checks()
    print("        a       U4       B_b/b      D_b/sqrt(a)    log(J_b/J_a)/a")
    for e in (7, 9, 10, 12, 16, 20, 24, 28):
        a = 2**e
        U, scale, size, rate = family(a)
        print("%9d  %9.4f  %10.4f  %12.6f      %12.8f" % (a, U, scale, size, rate))
    assert size < 1 and abs(rate-log(4)) < 1e-4
    print("The last column is the lower dimension contribution only.")
