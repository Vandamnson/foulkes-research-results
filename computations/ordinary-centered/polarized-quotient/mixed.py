"""Exact full-plethysm checks for the mixed differences. Python standard library."""
from collections import Counter
from functools import cache
from itertools import permutations


def partitions(size, length, cap):
    if size == 0:
        yield ()
    elif length:
        for part in range(min(size, cap), (size+length-1)//length-1, -1):
            for tail in partitions(size-part, length-1, part):
                yield (part,)+tail


def remainders(weight, k, c):
    """Remove k copies of a monomial of degree c."""
    if not c:
        yield weight
    elif weight:
        hi = min(c, weight[-1]//k)
        lo = max(0, c-sum(x//k for x in weight[:-1]))
        for v in range(lo, hi+1):
            z = weight[-1]-k*v
            for rem in remainders(weight[:-1], k, c-v):
                yield rem+((z,) if z else ())


@cache
def weight_count(c, weight):
    # Logarithmic derivative of prod_{|u|=c} (1-z X^u)^(-1).
    if not weight:
        return 1
    n, r = divmod(sum(weight), c)
    assert not r
    if n == 1 or len(weight) == 1:
        return 1
    value = sum(weight_count(c, tuple(sorted(rem, reverse=True)))
                for k in range(1, n+1) for rem in remainders(weight, k, c))
    value, r = divmod(value, n)
    assert not r
    return value


@cache
def signs(h):
    return [(p, (-1)**sum(y > x for i, x in enumerate(p) for y in p[:i]))
            for p in permutations(range(h))]


@cache
def coefficient(n, c, mu):
    if not mu:
        return 1
    if n <= len(mu) or n*c-sum(mu) < mu[0] or not c:
        return 0
    shape = (n*c-sum(mu),)+mu
    total = 0
    for p, sign in signs(len(shape)):
        wt = tuple(x+s-i for i, (x, s) in enumerate(zip(shape, p)))
        if min(wt) >= 0:
            total += sign*weight_count(c, tuple(sorted(filter(bool, wt), reverse=True)))
    assert total >= 0, (n,c,mu,total)
    return total


def mixed(n, c, mu):
    return (coefficient(n,c,mu)-coefficient(n-1,c,mu)
            -coefficient(n,c-1,mu)+coefficient(n-1,c-1,mu))


def verify(maxside, height):
    stats = Counter()
    for i in range(2, maxside+1):
        for j in range(1, i):
            for size in range(1, i*j):
                for mu in partitions(size, height-1, i*j-size):
                    m, w = (mu+(0,0))[:2]
                    h = len(mu)+1
                    if h > j or m < i or m+w >= i+j:
                        continue
                    left, right = mixed(i,j,mu), mixed(j,i,mu)
                    assert left >= right >= 0, (i, j, mu, left, right)
                    stats["checked"] += 1
                    stats["paid"] += right > 0
                    stats["strict"] += left > right
                    stats["edge"] += m+w == i+j-1
                    stats["full"] += h == j
                    stats["short"] += size+m > (i-1)*(j-1)+1
                    if m+w <= j+h:
                        source = coefficient(j,i,mu)
                        target = coefficient(i,j,mu)
                        assert target >= source
                        census = sum(mixed(p,q,mu)-mixed(q,p,mu)
                                     for p in range(j+1,i+1) for q in range(1,j+1))
                        assert census == target-source
                        stats["ordinary"] += 1
                        stats["ordinary_strict_positive"] += target > source > 0
    print("side <=",maxside,"height <=",height,dict(sorted(stats.items())),flush=True)


def tall(a):
    mu = (a+1,)+(a-1,)*(a-2)
    i = a+1
    target, source = coefficient(i,a,mu), coefficient(a,i,mu)
    extra = mixed(i,a-1,mu)
    assert target >= source+extra and min(source,extra) > 0
    print("tall", (3*a-3,)+mu,"source",source,"target",target,"extra",extra,flush=True)


if __name__ == "__main__":
    for side, height in ((11,3),(8,4),(7,5),(6,6)):
        verify(side,height)
    for a in (5,7):
        tall(a)
