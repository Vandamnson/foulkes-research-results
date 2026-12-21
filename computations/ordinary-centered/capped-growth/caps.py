"""Equations (3), (4), (6) and the four double sites, over the integers."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import decompose, interlace, normal, orbits, partitions, plethysm


@cache
def lists(s, tail, b, omit, total):
    # Log derivative on nonempty pairs with vector monomials distinguished.
    if not tail and not s:
        return (1,)
    size = s+sum(tail)
    ans = [0]*(size+1)
    for j in range(1, max((s,)+tail)+1):
        for ys in product(*(range(1+y//j) for y in tail)):
            k = sum(ys)
            for i in range(int(not k), min(b-k if total else b, s//j)+1):
                if omit and i==0 and k==1:
                    continue
                wt = normal(y-j*r for y,r in zip(tail,ys))
                for u, c in enumerate(lists(s-i*j,wt,b,omit,total)):
                    ans[u+j] += c
    for i in range(1,len(ans)):
        ans[i], rem = divmod(ans[i],i)
        assert rem==0
    return tuple(ans)


@cache
def W(n,b,s,p,h,mode):
    omitted = mode in {"W","strict"}
    return decompose(list(partitions(p,h)),lambda w:
                     sum(lists(s,w,b,omitted,mode!="W")[:n+1]))


def check():
    count = Counter()
    for a,b,j,stop in [(4,8,6,12),(5,10,6,15),(6,12,7,19),(6,13,8,20)]:
        sizes = [list(partitions(d,3)) for d in range(stop+1)]
        lower, upper = (plethysm(j,i,sizes) for i in (a,b))
        for mu in upper:
            if len(mu)<2 or mu[0]<a+1:
                continue
            m, nu = mu[0],mu[1:]
            s0 = m-a-1
            p = sum(nu)
            loss = upper[mu]-lower[mu]
            C = 0
            for mask in product((0,1), repeat=len(nu)):
                rho = tuple(x-i for x,i in zip(nu,mask))
                if rho!=tuple(sorted(rho,reverse=True)):
                    continue
                C += (-1)**sum(mask)*W(j-1,b,s0,sum(rho),len(nu),"full")[normal(rho)]
            z = W(j-1,b,s0,p,len(nu),"W")[nu]
            strict = W(j-1,b,s0,p,len(nu),"strict")[nu]
            z2 = W(j-2,b,s0,p,len(nu),"W")[nu]
            assert 0<=loss<=C<=strict<=z and loss<=2*b*z2, (mu,loss,C,strict,z)
            count["shapes"] += 1
            count["positive cap losses"] += loss>0
            count["positive omitted-site bounds"] += z>0
            count["sharp first bounds"] += z==loss>0
            count["strict second step"] += strict>C
    for n,b in [(3,3),(4,4),(5,4)]:
        for p in range(1,6):
            for s in range(n*b//2+1):
                raw = W(n,b,s,p,2,"full")
                assert raw==decompose(list(partitions(p,2)),lambda w:
                                      sum(orbits(normal((s,)+w),1,b)[:n+1]))
                for nu,x in W(n,b,s,p,2,"W").items():
                    y = W(n,b,s,p,2,"strict")[nu]
                    if s:
                        assert W(n,b,s-1,p,2,"W")[nu]<=x
                    count["rectangular cap active"] += x>y
                    count["site omission active"] += raw[nu]>y
                    count["rectangular comparisons"] += 1
    for key in sorted(count):
        print(key, count[key])
    assert min(count.values())>0


def four():
    monomials = list(combinations_with_replacement(range(4),2))
    by_weight = Counter()
    for chosen in combinations(monomials,4):
        cnt = Counter(i for pair in chosen for i in pair)
        by_weight[tuple(cnt[i] for i in range(4))] += 1
    # No shape has over four rows by Pieri.
    shapes = decompose(partitions(8,4),lambda w: by_weight[w+(0,)*(4-len(w))])
    nz = {k:v for k,v in shapes.items() if v}
    assert nz=={(5,1,1,1):1,(4,3,1):1}
    print("Four-site exterior character",nz)
    print("Dimension on four letters",sum(by_weight.values()))


if __name__=="__main__":
    check()
    four()
