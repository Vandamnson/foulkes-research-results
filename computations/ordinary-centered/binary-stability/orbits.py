"""Count the free monomial orbits and compare with the original coefficients."""
from itertools import product
from pathlib import Path
from functools import cache
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"mixed-center"))
from mixed import mixed, direct, perms, mixed_weight
assert __debug__


def partitions(n, r, bound=10**9):
    if n == 0:
        yield ()
    elif r:
        for i in range(min(n, bound), 0, -1):
            for rest in partitions(n-i, r-1, i):
                yield (i,)+rest


def subtract(a, b):
    return tuple(x-y for x, y in zip(a,b))


@cache
def fixed_weight(d, e, sigma, theta):
    wt = sigma+theta
    r = len(sigma)
    modes = []
    for sub in product(*(range(i+1) for i in wt)):
        h, v = sum(sub[:r]), sum(sub[r:])
        m = d+v-h
        if m < 0 or not (h+v):
            continue
        if d == 1:
            if (h, v) not in ((1,0), (0,1), (1,1)):
                modes.append((0, sub))
        else:
            for a in range(m+1):
                if (h,v) == (1,0):
                    continue
                if (h,v) == (0,1) and a in (1,2):
                    continue
                if (h,v) == (1,1) and a == 1:
                    continue
                modes.append((2*a-m, sub))
    modes.sort(key=lambda x: -sum(x[1]))

    def count(gens, fixed):
        @cache
        def recurse(start, rem, delta):
            if not any(rem):
                if d == 1:
                    return 1
                if fixed:
                    return int(delta == 0 and e % 2 == 0)
                # Exactly one balancing auxiliary monomial if present.
                return int(abs(delta) <= e and (e-delta) % 2 == 0)
            value = 0
            for i in range(start, len(gens)):
                bias, amount = gens[i]
                more = subtract(rem, amount)
                if min(more, default=0) >= 0:
                    value += recurse(i, more, delta+bias)
            return value
        result = recurse(0, wt, 0)
        recurse.cache_clear()
        return result

    full = count(modes, False)
    if d == 1:
        return full
    paired = [(0, u if b == 0 else tuple(2*z for z in u)) for b,u in modes if b >= 0]
    fixed = count(paired, True)
    assert (full+fixed) % 2 == 0
    return (full+fixed)//2


@cache
def stable(d, e, sigma, theta):
    value = 0
    for a, p in perms(len(sigma)):
        for b, q in perms(len(theta)):
            s = tuple(sorted((i+j for i,j in zip(sigma,a)), reverse=True))
            t = tuple(sorted((i+j for i,j in zip(theta,b)), reverse=True))
            if min(s+t, default=0) >= 0:
                value += p*q*fixed_weight(d, e, s, t)
    assert value >= 0
    return value


def test(b, sigma, theta, check_direct):
    a, c = b-1, b+1
    h, v = sum(sigma), sum(theta)
    w = h+v
    e = 2+h-v
    if e < 0 or len(sigma)+len(theta)+1 > a or e+max(sigma, default=0)>c:
        return None
    lam = ((tuple(c+i for i in theta))+(c,)*(a-1-len(sigma)-len(theta))+
           tuple(c-i for i in reversed(sigma))+(e,))
    assert sum(lam) == a*b and lam == tuple(sorted(lam, reverse=True))
    A, B = [stable(d,e,sigma,theta) for d in (1,2)]
    S, T = [mixed(b+d-2,d,1,(c,)*(d-1)+(c-e,)+sigma,theta) for d in (1,2)]
    if check_direct:
        shape = tuple(i for i in lam if i)
        assert (S,T) == (direct(a,b,shape), direct(b,a,shape))
    assert 0 <= S <= A <= B and 0 <= T <= B
    if a >= w:
        assert A == S
    if b >= w+1+max(sigma, default=0)+max(theta, default=0):
        assert B == T
    if b == 2*w-1:
        assert B-T == int(max(len(sigma),len(theta)) <= 1)
    assert S <= T
    return S,T,A,B


def run():
    total = direct_count = onset = edge = loss = strict = below = 0
    for b in (3, 5, 7, 9, 11, 13):
        for w in range(0, min(8, (b+5)//2)+1):
            for h in range(w+1):
                for sigma in partitions(h, 2):
                    for theta in partitions(w-h, 2):
                        if len(sigma)+len(theta)>3 or (b >= 9 and len(sigma)>1) or (b >= 11 and len(theta)>1):
                            continue
                        ans = test(b, sigma, theta, b <= 5)
                        if ans is None:
                            continue
                        S,T,A,B = ans
                        total += 1
                        direct_count += b <= 5
                        threshold = w+1+max(sigma, default=0)+max(theta, default=0)
                        onset += b >= threshold
                        strict += threshold <= b < 2*w+1
                        edge += b == 2*w-1
                        loss += b == 2*w-1 and B-T == 1
                        below += b < 2*w-1
        mixed_weight.cache_clear()
    print(total, "mixed comparisons,", direct_count, "also by direct plethysm")
    print(onset, "in exact range,", strict, "below the coarse onset")
    print(edge, "at b=2w-1,", loss, "with a one-copy loss,", below, "below that edge")
    for sigma, theta in (((1,),(3,)), ((2,),(2,)), ((2,),(1,)), ((1,1),(2,)), ((),(2,))):
        w = sum(sigma+theta)
        b = 2*w-1
        print(f"b={b} sigma={sigma} theta={theta}   (S,T,A,B)={test(b,sigma,theta,b<=5)}")


if __name__ == '__main__':
    run()
