"""Cyclic clearings, support bounds and a two-power coefficient estimate."""
from math import comb, log2, ceil
from random import Random


def cyclic(n, d, h):
    return n//d + (h < n % d)


def check(d, k, E, H, L):
    s = d-1
    assert 2*ceil(d/10) <= d//4
    assert 2*(d//32)+ceil(log2(d)) <= d//4
    assert s > d//32 + ceil(log2(d))
    e, j = [], []
    for h in range(d):
        later = 2*cyclic(H+L, d, h)
        later += sum(cyclic(H+L, d, (h-i) % d) for i in range(k))
        marked = (k-1)*cyclic(E, d, h)+cyclic(E, d, (h-1) % d)
        e.append(later+marked)
        j.append(cyclic(H, d, h) if k == 2 else 0)
    assert max(e)-min(e) <= 2*k+2
    assert max(j)-min(j) <= 1
    assert sum(e) == (2+k)*(H+L)+k*E
    assert sum(j) == H*(k == 2)
    assert max(s*a+(s+2)*b for a, b in zip(e, j)) <= (
        s*(sum(e)//d+2*k+2)+(s+2)*(sum(j)//d+1))


def estimate(s, e, j):
    # Count off-diagonal selections in a single column.
    n = e+j
    m = 8*(s+2)*n
    for v in range(1, n+1):
        total = 0
        for b in range(max(0, v-e), min(v, j)+1):
            total += comb(e, v-b)*comb(j, b)
            t = s*v+2*b
            assert (2*t)**t*(4*n)**(s*v) <= m**t*v**(s*v)
        assert total == comb(n, v)


if __name__ == "__main__":
    rng = Random(133)
    n = 0
    for d in (40, 64, 77, 97, 117, 193, 248, 299):
        for k in (2, 3):
            for i in range(150):
                E, H, L = (rng.randrange(10**(i % 50+1)) for _ in range(3))
                check(d, k, E, H, L if k == 2 else 0)
                n += 1
    print("cyclic clearings and support", n)
    count = 0
    for s in (4, 12, 31, 59, 77):
        for e in range(10):
            for j in range(10):
                estimate(s, e, j)
                count += 1
    print("exponent and binomial bounds", count)
