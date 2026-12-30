"""Uncomplemented plethysm comparisons by Newton recursion and horizontal strips."""
from functools import cache
from itertools import combinations_with_replacement, product

assert __debug__


@cache
def strips(lam, step):
    """Triples (size, previous label, coefficient) for h_size(X^step)."""
    n = len(lam)
    beads = [part + n - i for i, part in enumerate(lam, 1)]
    choices = []
    for i, bead in enumerate(beads):
        stop = next((b for b in beads[i+1:] if (bead-b) % step == 0), -1)
        choices.append(range(bead, stop, -step))
    result = []
    for raw in product(*choices):
        ordered = sorted(raw, reverse=True)
        mu = tuple(x + i - n for i, x in enumerate(ordered, 1) if x + i > n)
        size, rem = divmod(sum(lam) - sum(mu), step)
        assert rem == 0 and len(set(raw)) == n
        crossings = sum(x < y for i, x in enumerate(raw) for y in raw[i+1:])
        result.append((size, mu, (-1)**crossings))
    return tuple(result)


@cache
def multiplicity(n, d, lam):
    """Coefficient of s_lam in h_n[h_d]."""
    assert sum(lam) == n*d
    if len(lam) > n:
        return 0
    if n < 2 or len(lam) == 1:
        return 1
    total = 0
    for m in range(1, n+1):
        for size, mu, sign in strips(lam, m):
            if size == d and len(mu) <= n-m:
                total += sign*multiplicity(n-m, d, mu)
    q, r = divmod(total, n)
    assert not r and q >= 0
    return q


def example(a,m,g,h,s):
    """Small versions of the family, below the width hypothesis."""
    lam=((m+g+1)*a+s,)+(a+s,)*h+(a,)*(a-m-2*h-2)+(a-s,)*(h+1)
    assert len(lam)==a-m and lam[-1]>0 and sum(lam)==a*(a+g)
    assert lam[0]-lam[1]==(m+g)*a
    assert h*s==sum(max(x-a,0) for x in lam[1:])
    source=multiplicity(a,a+g,lam)
    target=multiplicity(a+g,a,lam)
    assert source<=target
    print(a,m,g,h,s,lam,source,target,flush=True)


if __name__=="__main__":
    count=0
    for m,h,s,g in product((0,1,2,3,10,128),(1,2,101),(2,3,17),(1,2,27)):
        j=(h+1)*s
        w=m+1
        a=4096*(w+1)**2*(2*w+1).bit_length()*w*j*(s-1)-s
        n=a-m-2*h-2
        assert n>0 and a>s and j+2<a
        first=(m+g+1)*a+s
        assert first-(a+s)==(m+g)*a
        assert first+h*(a+s)+n*a+(h+1)*(a-s)==a*(a+g)
        assert 1+h+n+h+1==a-m
        count+=1
    print("Parameter instances at the proposed threshold",count)
    print("Small examples below the width hypothesis")
    print("a m g h s lambda source target")
    count=0
    for a in range(4,8):
        for m,g,h,s in product(range(4),(1,2),(1,2),(2,3)):
            if m+2*h+2<=a and (a<7 or (g==1 and m>=1)):
                example(a,m,g,h,s)
                count+=1
    print("Small comparisons",count)
