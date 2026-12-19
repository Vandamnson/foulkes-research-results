"""Expand the correction (11) by degree, independently of ground extraction."""
from functools import cache
from itertools import product
from collections import Counter
from orbits import partitions, perms, test
assert __debug__


@cache
def coefficient(r, wt, L):
    """Omit (1+...+z^e)/(1+z). The uncharged single letters fill any unused weight."""
    if L < 0:
        return 0
    zero = (0,)*len(wt)
    if not L:
        return 1
    factors = []
    for j in range(len(wt)):
        unit = tuple(int(k == j) for k in range(len(wt)))
        factors.append((2 if j < r else 1, unit, j < r))
    for i in range(r):
        for j in range(r, len(wt)):
            factors.append((4, tuple(int(k in (i,j)) for k in range(len(wt))), True))
    for sub in product(*(range(k+1) for k in wt)):
        s, t = sum(sub[:r]), sum(sub[r:])
        if s+t < 2:
            continue
        for j in range(2*(s+t-1), min(L, s+3*t)+1):
            factors.append((j, sub, False))
    dic = {(0, zero): 1}
    for cost, u, numerator in factors:
        out = Counter(dic)
        for (i, m), value in dic.items():
            while i+cost <= L:
                m = tuple(a+b for a,b in zip(m,u))
                if any(a > b for a,b in zip(m,wt)):
                    break
                i += cost
                out[i,m] += -value if numerator else value
                if numerator:
                    break
        dic = {k:v for k,v in out.items() if v}
    return sum(v for (i, m),v in dic.items() if i == L)


def correction(sigma, theta, L):
    e = 2+sum(sigma)-sum(theta)
    total = 0
    for a, p in perms(len(sigma)):
        for b, q in perms(len(theta)):
            s = tuple(sorted((i+j for i,j in zip(sigma,a)), reverse=True))
            t = tuple(sorted((i+j for i,j in zip(theta,b)), reverse=True))
            if min(s+t,default=0) < 0:
                continue
            for k in range(L+1):
                mult = sum((-1)**(k-i) for i in range(min(e,k)+1))
                if mult:
                    total += mult*p*q*coefficient(len(s), s+t, L-k)
    return total


def compare():
    trials = Counter()
    changes = Counter()
    for b in (3, 5, 7, 9, 11, 13):
        for w in range((b+1)//2, min(b, 9)+1):
            for h in range(w+1):
                for sigma in partitions(h, 2):
                    for theta in partitions(w-h, 2):
                        if (len(sigma)+len(theta) > 3 or
                            (b >= 9 and len(sigma)>1) or (b >= 11 and len(theta)>1)):
                            continue
                        result = test(b, sigma, theta, b <= 5)
                        if result is None:
                            continue
                        S,T,A,B = result
                        L = 2*w-b-1
                        loss = correction(sigma,theta,L)
                        assert loss == B-T, (b,sigma,theta,result,loss)
                        trials[L] += 1
                        changes[L] += bool(loss)
    print(sum(trials.values()), "exact coefficient comparisons")
    for L in sorted(trials):
        print(f"L={L}   checked={trials[L]} nonzero={changes[L]}")


if __name__ == '__main__':
    compare()
