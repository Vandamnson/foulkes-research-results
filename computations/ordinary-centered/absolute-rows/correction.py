"""Exact average of the uncut product in (32) at zero, without class factors."""
from collections import deque
from math import comb, log, prod


def fixed_average(N, D, s):
    # At K_i=N-U_i, h_(d-K_i)(1^s)=h_(D-1+U_i)(1^s).
    # The product of centering exponentials is one. Under the ordinary
    # law all weak compositions of N into N parts have the same mass.
    def h(k):
        return comb(D-1+k+s-1, s-1)
    # Y=sum h(k)z^k=P/(1-z)^s, so (1-z)P (Y^N)'=N((1-z)P'+sP)Y^N.
    P = [sum((-1)**i*comb(s, i)*h(j-i) for i in range(j+1))
         for j in range(s+1)]
    assert P[-1] == 0
    terms = deque([P[0]**N], maxlen=s)
    for k in range(1, N+1):
        rhs = 0
        for j in range(1, min(s, k)+1):
            c = N*(j*P[j]+(s+1-j)*P[j-1])-(k-j)*(P[j]-P[j-1])
            rhs += c*terms[-j]
        v, rem = divmod(rhs, k*P[0])
        assert rem == 0 and v > 0
        terms.append(v)
    return terms[-1], comb(2*N-1, N)*h(1)**N


def compositions(n, r):
    if r == 1:
        yield (n,)
        return
    for i in range(n+1):
        for tail in compositions(n-i, r-1):
            yield (i,)+tail


if __name__ == "__main__":
    checks = 0
    for N in range(1, 8):
        for D in (2, 4, 7):
            for s in (3, 4, 8):
                a, b = fixed_average(N, D, s)
                exact = count = 0
                for x in compositions(N, N):
                    exact += prod(comb(D-1+j+s-1, s-1) for j in x)
                    count += 1
                assert a == exact and b == count*comb(D+s-1, s-1)**N
                checks += 1
    print("Exact recurrence versus enumeration:", checks)
    print("u    N       log(ordinary mean of full product) / u")
    previous = 0
    for u in (3, 4, 6, 8, 10, 12, 16, 20):
        p, q = fixed_average(u**3, u, 8)
        assert 0 < p < q
        result = (log(p)-log(q))/u
        assert -7 < result < previous
        previous = result
        print("%2d  %5d       % .6f" % (u, u**3, result))
    print("The average omits minimization, the cutoff and the class logarithm.")
