"""An explicit cover of gaps by even determinant sizes.

No sieve is required. At each uncovered k find a prime by trial division
and keep its witness for all subsequent k through the corresponding M.
"""
from math import isqrt
assert __debug__


def prime(n):
    return n >= 2 and all(n % j for j in range(2,isqrt(n)+1))


def order(k):
    m = k+k%2
    while not (prime(m-1) or prime(m+1)):
        m += 2
    return m


def cover(limit):
    # Need 3M+k <= ceil(30k/7)+1. Choose the largest such even M
    # with M+1 or M-1 prime, for a short certificate.
    k = 4
    out = []
    boundary = []
    while k <= limit:
        maximum = ((30*k+6)//7 + 1 - k)//3
        m = maximum-maximum%2
        while m >= k and not (prime(m-1) or prime(m+1)):
            m -= 2
        assert m >= k
        p = m+1 if prime(m+1) else m-1
        assert prime(p) and abs(m-p)==1
        out.append((k,m,p))
        for j in range(k,min(m,limit)+1):
            difference = 3*m+j-(30*j+6)//7
            assert difference <= 1
            if difference == 1:
                boundary.append(j)
        k = m+1
    # The greedy certificate is allowed to choose a larger M than necessary.
    # Check again with the least witness wherever it gives a boundary.
    actual = [(k,order(k)) for k in boundary
              if 3*order(k)+k > (30*k+6)//7]
    assert actual == [(5,6),(7,8),(25,28)]
    print("checked every k in 4.."+str(limit))
    print("boundary gaps with least M", actual)
    print("intervals",len(out),"listed as first gap, last gap, prime")
    for a,b,p in out:
        print(a,b,p)


if __name__ == "__main__":
    cover(396738)
