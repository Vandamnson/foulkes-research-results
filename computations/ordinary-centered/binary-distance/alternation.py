"""Test the split absorption estimate with genuine binary transvectants."""
from collections import Counter
from functools import cache
from itertools import permutations,product
from math import comb,perm
assert __debug__


@cache
def tr(d,x,c,y,t):
    # Coefficient of z^(x+y-t) from transvecting X_0^(d-x) X_1^x
    # and Y_0^(c-y) Y_1^y, using the unnormalized t-th determinant.
    if not (0<=x<=d and 0<=y<=c and t<=min(d,c)):
        return 0
    return sum((-1)**a*comb(t,a)*perm(d-x,t-a)*perm(x,a)*perm(c-y,a)*perm(y,t-a)
               for a in range(t+1))


def contractions(deg,x,sites,orders):
    val = 1
    for (c,y),t in zip(sites,orders):
        val *= tr(deg,x,c,y,t)
        if not val:
            return 0
        deg += c-2*t
        x += y-t
    return val


def compositions(n,k):
    if k==1:
        yield (n,)
        return
    for a in range(n+1):
        for tail in compositions(n-a,k-1):
            yield (a,)+tail


def check(r,early):
    # Old degree c, one invariant bracket between cluster X and new Y,
    # and one bracket between each later old position and Y.
    c = r+2
    D = 2*c+1
    M = r+1+early
    late = r-early
    e = 1+late
    cutoff = e+comb(r,2)
    perms = [(v,(-1)**sum(a>b for i,b in enumerate(v) for a in v[:i]))
             for v in permutations(range(r))]
    low = nonalt = sharp = 0
    for total in range(e,cutoff+1):
        for orders in compositions(total,r+1):
            # Absorbing Y uses the bracket with X. The degree in the
            # cluster has increased by M before this contraction.
            if not orders[early]:
                continue
            val = 0
            individual = False
            for v,sign in perms:
                d,x,coeff = D,0,1
                for y,t in zip(v[:early],orders[:early]):
                    coeff *= tr(d,x,c,y,t)
                    if not coeff:
                        break
                    d,x = d+c-2*t,x+y-t
                if not coeff:
                    continue
                part = 0
                for bits in product((0,1),repeat=e):
                    # Expand (Y-X) and all (Y-Z_i) on the chart.
                    sites = [(c+1,e-sum(bits))]
                    sites += [(c+1,y+b) for y,b in zip(v[early:],bits[1:])]
                    part += (-1)**sum(bits)*contractions(d+M,x+bits[0],sites,orders[early:])
                individual |= bool(part)
                val += sign*coeff*part
            if total<cutoff:
                assert not val,(r,early,orders,val)
                nonalt += individual
                low += 1
            else:
                sharp += int(val!=0)
    return low,nonalt,sharp


def main():
    total = Counter()
    for r in range(1,5):
        for early in range(r+1):
            low,nonalt,sharp = check(r,early)
            print("absorbed",r,"before",early,"lower tests",low,
                  "requiring alternation",nonalt,"at equality nonzero",sharp)
            total.update(dict(low=low,nonalt=nonalt,sharp=sharp))
    assert total["nonalt"] and total["sharp"]
    print("below predicted loss",total["low"],"requiring alternation",total["nonalt"])
    print("nonzero at the predicted loss",total["sharp"])


if __name__=="__main__":
    main()
