"""Check both telescopings by independent character computations in small ranks."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import centered, decompose, interlace, normal, orbits, partitions


@cache
def mult(n, lo, s, size, height):
    # lo=1 permits empty sites, lo=2 uses n non-singletons.
    def weight(w):
        u = normal((s,)+w)
        vals = orbits(u, lo, sum(u))
        if lo==1:
            return sum(vals[:n+1])
        return vals[n] if n<len(vals) else 0
    return decompose(partitions(size,height), weight)


def free(n, lo, s, rho):
    return mult(n,lo,s,sum(rho),len(rho))[rho]


@cache
def euler(n, lo, s, rho):
    # Multiply by E in the shape alphabet, by vertical strips.
    total = 0
    for mask in product((0,1),repeat=len(rho)):
        sub = tuple(x-i for x,i in zip(rho,mask))
        if sub==tuple(sorted(sub,reverse=True)):
            total += (-1)**sum(mask)*free(n,lo,s,normal(sub))
    return total


def B(v,rho):
    return euler(v,2,0,rho)


def A(v,s,nu):
    assert s>v
    return euler(v,2,s,nu)


def C(n,s,nu):
    return euler(n,1,s,nu)


def test():
    stats = Counter()
    for n in range(4,8):
        for m in range(n+2,12):
            for p in range(1,7):
                for nu in partitions(p,3):
                    mu = (m,)+nu
                    rho_list = interlace(mu)
                    cut = n-2
                    s0 = m-cut-1
                    loss = sum(centered(n-1,r) for r in rho_list if sum(r)<=p+s0)
                    centered_sum = sum(centered(n-1,(s+p-sum(t),)+t)
                                       for s in range(s0+1) for t in interlace(nu)
                                       if s+p-sum(t)>=nu[0])
                    c = C(n-1,s0,nu)
                    assert 0<=loss<=centered_sum==c<=free(n-1,1,s0,nu)
                    stats["loss"] += 1
                    stats["strict"] += int(loss<c)
                    t = 2
                    window = 0
                    for v in range(n+1):
                        exact = surplus = 0
                        for j in range(n-t+1,n+1):
                            if v>j:
                                continue
                            s = m-j+v
                            keep = 0
                            for r in rho_list:
                                if sum(r)!=s+p:
                                    continue
                                val = B(v,r)
                                assert 0<=val<=free(v,2,0,r)
                                keep += val
                                stats["Koszul"] += 1
                            exact += keep
                            for tau in interlace(nu):
                                u = p-sum(tau)
                                if u<=j-v:
                                    continue
                                extra = B(v,(s+u,)+tau)
                                assert 0<=extra<=free(v,2,s+u,tau)
                                surplus += extra
                                stats["positive errors"] += int(extra>0)
                        window += exact
                        if 1<=v<=n-t+1:
                            g = m-(n-t+1)+v
                            assert A(v,g,nu)-A(v,g-t,nu)==exact+surplus
                            stats["second"] += 1
                    assert window==centered(n,mu)-centered(n-t,mu)
                    stats["increments"] += 1
    assert stats["strict"] and stats["positive errors"]
    for key in sorted(stats):
        print(key,stats[key])


if __name__=="__main__":
    test()
