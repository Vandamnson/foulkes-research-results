"""Direct bracket calculations over Q. No plethysm computations in the matrices."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
from mixed import mixed, partitions


def minus(w, u):
    return tuple(x-y for x,y in zip(w,u))


@cache
def multisets(n, c, wt, bottom=()):
    if not n:
        return ((),) if not any(wt) else ()
    if not n <= sum(wt) <= n*c:
        return ()
    out = []
    for x in product(*(range(e+1) for e in wt)):
        if x >= bottom and 1 <= sum(x) <= c:
            for tail in multisets(n-1,c,minus(wt,x),x):
                out.append((x,)+tail)
    return tuple(out)


def lower(x, i, j=None):
    u = list(x)
    u[i] -= 1
    if j is not None:
        u[j] += 1
    return tuple(u)


def operators(key):
    # Translation of the brackets modulo constants. Also apply all
    # simple raising operators on brackets and donor together.
    donor, slots = key
    out = Counter()
    for r, x in enumerate((donor,)+slots):
        for k, a in enumerate(x):
            if not a:
                continue
            if r and sum(x) > 1:
                target = tuple(sorted(slots[:r-1]+slots[r:]+(lower(x,k),)))
                out['D',k,donor,target] += a
            if k:
                if r:
                    target = tuple(sorted(slots[:r-1]+slots[r:]+(lower(x,k,k-1),)))
                    out['E',k,donor,target] += a
                else:
                    out['E',k,lower(x,k,k-1),slots] += a
    return out


def transfer(key):
    donor, slots = key
    out = Counter()
    for k, a in enumerate(donor):
        if a:
            letter = tuple(int(j == k) for j in range(len(donor)))
            out[lower(donor,k),tuple(sorted(slots+(letter,)))] += a
    return out


def apply(op, v):
    out = Counter()
    for key, a in v.items():
        for u, b in op(key).items():
            out[u] += a*b
    return {k:b for k,b in out.items() if b}


def linear_deps(columns):
    # Integer elimination with explicit relation vectors.
    pivots = {}
    for key, col in columns:
        work = dict(col)
        v = {key:1}
        while work:
            lead = min(work)
            if lead not in pivots:
                pivots[lead] = work, v
                break
            other, scale = pivots[lead]
            a,b = other[lead],work[lead]
            def sub(x,y):
                return {u:t for u in x.keys()|y.keys()
                        if (t:=a*x.get(u,0)-b*y.get(u,0))}
            new = sub(work,other)
            v = sub(v,scale)
            g = gcd(*new.values(),*v.values())
            work = {u:t//g for u,t in new.items()}
            v = {u:t//g for u,t in v.items()}
        else:
            yield v


def vectors(p,n,c,mu):
    for x in product(*(range(k+1) for k in mu)):
        if sum(x) == p:
            for slots in multisets(n,c,minus(mu,x)):
                yield x,slots


def joint(p,n,c,mu):
    return list(linear_deps((v,operators(v)) for v in vectors(p,n,c,mu)))


def check(i,j,height,excess):
    stats = Counter()
    for d in range(i+j-1,i+j+excess):
        for mu in partitions(d,height,i+j+excess):
            if mu[0] < i or len(mu) > j-1:
                continue
            first = joint(i,j-1,j-1,mu)
            last = joint(j,i-1,j-1,mu)
            images = []
            for v in first:
                assert not apply(operators,v)
                for _ in range(i-j):
                    v = apply(transfer,v)
                    assert v and not apply(operators,v)
                images.append(v)
            assert not list(linear_deps(enumerate(images)))
            assert len(first) <= len(last)
            stats["shapes"] += 1
            stats["columns"] += len(first)
            stats["surplus"] += len(last)-len(first)
            # Compare the actual two mixed dimensions independently.
            if mu[0]+(mu[1] if len(mu)>1 else 0) < i+j:
                assert mixed(j,i,mu) <= len(first) <= len(last) <= mixed(i,j,mu), (i,j,mu)
                stats["chain"] += 1
            if sum(mu)+mu[0] <= (i-1)*(j-1)+1:
                assert mixed(i,j,mu) >= len(last)
                assert mixed(j,i,mu) >= len(first)
                if mixed(j,i,mu)>len(first):
                    stats["needs_more"] += 1
    print((i,j,height,excess),dict(sorted(stats.items())),flush=True)


if __name__ == '__main__':
    for args in ((5,4,3,3),(6,4,3,3),(7,4,3,3),(6,5,3,3),(7,5,3,3),(6,5,4,2)):
        check(*args)
    for mu in ((7,5,3),(8,4,3),(8,5,2)):
        i,j = 7,5
        counts = (mixed(j,i,mu),len(joint(i,j-1,j-1,mu)),
                  len(joint(j,i-1,j-1,mu)),mixed(i,j,mu))
        a,b,c,d = counts
        assert a>b and b<=c<=d and a<=d
        print("second site",mu,counts)
