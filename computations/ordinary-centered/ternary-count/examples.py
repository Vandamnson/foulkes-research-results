"""Integer sizes of the two example families, with no large multiplicity claims."""
from math import isqrt, log, log2
assert __debug__


def root(x, p, q):
    lo, hi = 0, x+1
    while hi-lo > 1:
        m = (hi+lo)//2
        if m**p*q <= x**p:
            lo = m
        else:
            hi = m
    return lo


def check(a, b, N, M, Q, m, width, height):
    L = N+m
    A = a*b-M-Q-L-m+1
    assert width*height == m and L >= 3+height
    assert a > L and A >= M+1 >= Q+1 >= width+1
    assert A+M+Q+2+(width+1)*height+L-3-height == a*b
    return L, N**3/(M*Q)


def main():
    print("regular: log2 a, rho, log2(m/sqrt L), m/N, (b-L)/a")
    for j in (32, 64, 128, 256, 512, 1024):
        a = 2**j
        l = int(j*log(2))
        b = a+root(a, 6, l)
        N = root(a, 3, l)
        s = isqrt(N//l)
        m = s*s
        L, rho = check(a, b, N, a*a//l, 3*a, m, s, s)
        print(j, *(f"{v:.7g}" for v in
                  (rho, log2(m)-log2(L)/2, m/N, (b-L)/a)))
    print("boundary: h, rho, m Y^2 log(N)/N, log2(e/a), (b-L)/a")
    for h in (8, 12, 16, 32, 64, 128, 256, 512, 1024):
        t = 2**h
        lengths = [1+t*(h-i) for i in range(h+1)]
        N = sum(lengths)
        assert N == h+1+t*h*(h+1)//2
        M0 = sum(v*(v-1)//2 for v in lengths)
        Q = sum(i*v for i, v in enumerate(lengths))
        assert M0+t*Q == sum((v-1+2*t*i)*v//2 for i, v in enumerate(lengths))
        a, b = 2*N, 2*N+root(N, 2, h)
        m = N//h**4
        cost = m*(m-1)//2
        M = M0+cost+2*a
        L, rho = check(a, b, N, M, Q, m, m, 1)
        # The triangle gives the cheapest N pairs at slope t exactly.
        assert M+t*Q-(M0+t*Q)-cost == 2*a
        assert m <= t
        if h >= 64:
            assert cost > a
        print(h, *(f"{v:.7g}" for v in
                  (rho, (m/N)*(Q/N)**2*log(N), log2(cost)-log2(a), (b-L)/a)))


if __name__ == "__main__":
    main()
