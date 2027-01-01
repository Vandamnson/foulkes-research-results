"""Dominance, paired exponents, and numerical margins in Dense.md."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate, permutations, product
from math import log, pi
from pair_check import shapes, interlaces


@lru_cache(None)
def kostka(nu,mu):
    if not mu: return int(not nu)
    return sum(kostka(eta,mu[1:]) for eta in shapes(sum(mu[1:]))
               if interlaces(nu,eta))


def dominance():
    total = 0
    for p in range(1,12):
        ps = tuple(shapes(p))
        for mu in ps:
            for lam in ps:
                if mu==lam: continue
                if any(a<b for a,b in zip(accumulate(mu+(0,)*p),
                                          accumulate(lam+(0,)*p))): continue
                for nu in ps:
                    assert kostka(nu,mu)<=kostka(nu,lam)
                    total += 1
    print("dominated weight comparisons",total)


def compositions(t,length,base):
    if length==1:
        if t>=base: yield (t,)
        return
    for k in range(base,t-(length-1)*base+1):
        for u in compositions(t-k,length-1,base):
            yield (k,)+u


def orbit_test():
    P,K,E = 10,8,5
    counts = Counter({(0,0,0):1})
    for d in range(1,P+1):
        for j in range(K+1):
            for r in range(1,E+1):
                for v in range(d,P+1):
                    for w in range(j,K+1):
                        counts[r,v,w] += counts[r-1,v-d,w-j]
    total = 0
    for p in range(1,P+1):
        for e in range(1,min(E,p)+1):
            for k in range(K+1):
                distinct = {tuple(sorted(zip(u,v)))
                            for u in compositions(p,e,1)
                            for v in compositions(k,e,0)}
                assert len(distinct)==counts[e,p,k]
                total += 1
    print("joint orbit comparisons",total)


def exact_total():
    # Small blocks test the sum matching argument separately from
    # the asymptotic constraints on x, h and the block sizes.
    checks = 0
    for r in (2,3):
        for blocks in ((1,2) if r==2 else (1,)):
            options = list(permutations(range(-2,3),r))
            arrays = [sum(t,()) for t in product(options,repeat=blocks)]
            sums = Counter(map(sum,arrays))
            f = 2*r*blocks
            equal = sum(v*v for v in sums.values())
            assert (1+2*f)*equal>=len(arrays)**2
            for extra in range(f):
                c = tuple(30+int(i<extra) for i in range(f))
                n = 0
                for a,b in product(arrays,repeat=2):
                    if sum(a)!=sum(b): continue
                    w = tuple(q+2*t for q,t in zip(c,a+tuple(-x for x in b)))
                    assert sum(w)==sum(c) and min(w)>=2
                    assert all(len(set(w[i:i+r]))==r for i in range(0,f,r))
                    n += 1
                assert n==equal
                checks += 1
    print("balanced block constructions",checks)


def margins():
    sq = pi*pi/6
    y = 10**5
    assert 1.41**2<2 and 1.41*0.71>1
    assert 0.71**3/(sq*y)<1e-5
    assert log(sq/0.71**3)+3.01<4.6
    assert 1/0.64<sq and 1.4*0.71<1
    assert 0.29-0.71*4.6/log(y)>0
    print("lower log margin at 10^5: %.6f"%(0.29*log(y)-0.71*4.6))


if __name__=="__main__":
    assert __debug__
    dominance()
    orbit_test()
    exact_total()
    margins()
