"""Check the interlacing, permutation and two-label calculations."""
from itertools import product
from collections import Counter
from math import comb
from small_support import lists

assert __debug__


def lines(lam, s):
    # Count two horizontal strips of lengths (s+i,s-i) going from
    # the repeated rectangle chi to the displayed lambda by interlacing.
    a = len(lam)
    chi = (s-1,)*(a-3)+(0,)
    bounds = []
    for i in range(a-1):
        lo = max(lam[i+1],chi[i] if i < a-2 else 0)
        hi = min(lam[i],chi[i-1] if i else lam[i])
        if lo > hi:
            return Counter()
        if lo != hi:
            bounds.append((lo,hi))
        else:
            bounds.append((lo,lo))
    nums = Counter({-sum(chi)-s: 1})
    for lo,hi in bounds:
        data = Counter()
        for j,m in nums.items():
            for r in range(lo,hi+1):
                data[j+r] += m
        nums = data
    return nums


def branch():
    count = nonzero = 0
    for a in range(18,30,2):
        D = a+1-18
        for x in range(D+2):
            for y in range(x+1):
                v = x+y+2
                for q in range(v//2+1):
                    p = v-q
                    lam = (D+1+p,D+1+q)+(D+1,)*(a-5)+(D+1-y,D+1-x,0)
                    assert len(lam)==a and sum(lam)==a*D+18
                    # A type with highest half difference j contributes 1
                    # on the central weight with swap (-1)**(s-j).
                    s = D+2
                    N = lines(lam,s)
                    actual = sum(N[j]-N[j+1] for j in range(s+1) if (s-j)%2 == 0)
                    m = min(x-y,p-q)
                    pred = sum((q+D+1-x+j)%2 == 0 for j in range(m+1))
                    assert actual == pred
                    assert pred <= 1+m//2
                    count += 1
                    nonzero += int(actual>0)
    print("two deletions",count,"nonzero fixed spaces",nonzero)


def profiles():
    stats = Counter()
    for s in range(1,19):
        for v in lists(18,s,18):
            h = sum(x>1 for x in v)
            l = s-h
            e = 18-s
            if l >= h+3:
                stats["star"] += 1
            elif h>=3 and s>=6 and e>=6:
                stats["twelve"] += 1
            elif s==1:
                stats["one label"] += 1
            else:
                assert 2 <= s <= 6
                stats["small"] += 1
    assert sum(stats.values()) == 385
    print("all profiles",dict(sorted(stats.items())))
    for l in range(4,19):
        assert all(m+l <= comb(m+l,l-1) for m in range(101))


def bounds():
    count = 0
    for w,delta,b in product(range(2,500),range(2),range(19,150)):
        if b%2==0 and b>=6*w+4:
            assert b >= 3*(8*w-b+delta)+10
        elif b%2 and b>=7*w-6:
            v = (2-delta)*(w-1)
            assert 4*b >= 7*(2*v-2+delta)+16+delta
        else:
            continue
        count += 1
    print("finite inequalities", count)


if __name__ == "__main__":
    profiles()
    branch()
    bounds()
