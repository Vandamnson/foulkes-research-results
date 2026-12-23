"""Test two-step operators by direct expansions at the first final output."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb

assert __debug__


@lru_cache(None)
def distinct(m, exps):
    # Sum over ordered distinct indices, evaluated with every positive power
    # sum equal to -m. Split off the last index and subtract coincidences.
    if not exps:
        return 1
    h, a = exps[-1], exps[:-1]
    res = -m*distinct(m,a)
    for i in range(len(a)):
        res -= distinct(m,tuple(sorted(a[:i]+(a[i]+h,)+a[i+1:])))
    return res


@lru_cache(None)
def avg(m,exps):
    pos = tuple(sorted(i for i in exps if i))
    return Fraction(distinct(m,pos), product_count(len(exps),len(pos)))


def product_count(n,r):
    a = 1
    for i in range(r):
        a *= n-i
    return a


def multiply_difference(pol,i,j,split,cap):
    # Variables x,y_1,...,y_d, then v_l=u_l-1. Keep Taylor degree <= cap.
    out = Counter()
    for mon,v in pol.items():
        for h,sign in ((i,1),(j,-1)):
            if h<split and sum(mon[:split])==cap:
                continue
            t = list(mon)
            t[h] += 1
            out[tuple(t)] += sign*v
    return {t:v for t,v in out.items() if v}


@lru_cache(None)
def first(m,k,d,r1,f,r):
    # Evaluate the first output at z=1. Input is the full bracket product
    # times X^r on the affine chart. Mutual spectator brackets cancel.
    split = d+1
    pol = {(t,)+(0,)*(d+f):comb(r,t) for t in range(min(r,r1)+1)}
    for s in range(split,split+f):
        for l in [0]*k+list(range(1,split)):
            pol = multiply_difference(pol,s,l,split,r1)
    out = Counter()
    for mon,v in pol.items():
        if sum(mon[:split])==r1:
            out[mon[split:]] += v*avg(m,mon[1:split])
    return {t:v for t,v in out.items() if v}


@lru_cache(None)
def shifted(m,exps):
    # Expand all (u-1) factors before using the second power sums.
    out = 0
    for t in product(*(range(b+1) for b in exps)):
        val = (-1)**(sum(exps)-sum(t))
        for a,b in zip(t,exps):
            val *= comb(b,a)
        out += val*avg(m,t)
    return out


def scalar(m,k,d,r1,i,f,r2):
    r = r1+r2-(k+d-i)*f
    assert r>=0
    # Homogeneity puts the second output at degree r2 in its input
    # before extraction. Its coefficient is thus recovered at z=1.
    val = 0
    for exps, coeff in first(m,k,d,r1,f,r).items():
        assert min(exps)>=i
        val += coeff*shifted(m+d,tuple(v-i for v in exps))
    return val


def exception(m,k,d,r):
    return m*(k+d-1)-k*d-r+1


def main():
    count = Counter()
    for k in range(1,4):
        for m in range(k+1,k+9):
            for d in range(4):
                for r1 in range(d+1):
                    e1 = k*d+comb(d,2)+r1
                    for i in range(1,k+d-r1+1):
                        for f in range(1,5):
                            for r2 in range(f+1):
                                options = set()
                                if r1:
                                    options.add(exception(m,k,d,r1))
                                if r2:
                                    options.add(exception(m+d,i,f,r2)-2*e1)
                                if len(options)>1:
                                    continue
                                P = next(iter(options),0)
                                r = r1+r2-(k+d-i)*f
                                if r<0:
                                    continue
                                val = scalar(m,k,d,r1,i,f,r2)
                                ok = r==0 or P==exception(m,k,d+f,r)
                                assert bool(val) == ok, (m,k,d,r1,i,f,r2,val)
                                if not r:
                                    assert (-1)**r2*val>0
                                    count["minimal"] += 1
                                elif ok:
                                    assert val==1
                                    count["positive"] += 1
                                else:
                                    count["cancellation"] += 1
                                if d==f==r1==1 and not r2:
                                    assert val==m-k
    assert min(count[x] for x in ("minimal","positive","cancellation"))>0
    print("minimal endpoint, predicted sign",count["minimal"])
    print("positive excess, allowed endpoint",count["positive"])
    print("nonnegative excess, forbidden endpoint",count["cancellation"])
    print("total direct compositions",sum(count.values()))


if __name__ == "__main__":
    main()
