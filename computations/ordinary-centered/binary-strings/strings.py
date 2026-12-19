"""Extract all spins relevant to the correction from the new action."""
from itertools import product
from collections import Counter
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"binary-stability"))
from correction import correction
from orbits import partitions, perms
assert __debug__


def spins_of_mode(u,t):
    """Weights, with repetitions, from the actual number of Z_0 letters."""
    if t == 0:
        return [0] if u == 2 else []
    m = 2+t-u
    if t == 1:
        return list(range(-m,m+1))
    return [a-b for a in range(m+1) for b in range(m+1-a)]


def symmetric_weights(cap,L):
    # Every positive-cost factor has u+t <= L//2+1, except that
    # t=1 has maximum u=L//2. Uncharged factors are filled at the end.
    return product(*(range(min(b,L//2+1)+1) for b in cap))


@cache
def count(r,cap,L):
    dic = {(0,(0,)*len(cap)):1}
    free = []
    for exps in symmetric_weights(cap,L):
        u,t = sum(exps[:r]), sum(exps[r:])
        for k in spins_of_mode(u,t):
            cost = u+3*t-k
            if cost == 0:
                assert u == 0 and t == 1
                free.append(exps)
                continue
            if cost > L:
                continue
            new = Counter(dic)
            for (n,wt),v in dic.items():
                while n+cost <= L:
                    n += cost
                    wt = tuple(i+j for i,j in zip(wt,exps))
                    if any(i > j for i,j in zip(wt,cap)):
                        break
                    new[n,wt] += v
            dic = dict(new)
    assert len(free) == sum(i > 0 for i in cap[r:])
    out = [0]*(L+1)
    for (cost,wt),value in dic.items():
        if wt[:r] == cap[:r]:
            out[cost] += value
    return tuple(out)


def top_strings(tail,theta,L):
    # Position q in this table corresponds to weight r+3v-q.
    h = [0]*(L+1)
    for a,p in perms(len(tail)):
        for b,s in perms(len(theta)):
            val = tuple(i+j for i,j in zip(tail+theta,a+b))
            if min(val,default=0) < 0:
                continue
            ordered = tuple(sorted(val[:len(tail)]))+tuple(sorted(val[len(tail):]))
            for q,w in enumerate(count(len(tail),ordered,L)):
                h[q] += p*s*w
    out = [h[0]]+[x-y for x,y in zip(h[1:],h)]
    assert min(out) >= 0
    return out


def predicted(e, a):
    L = len(a)-1
    return sum(value for i in range(e+1) for k,value in enumerate(a)
               if k+i <= L and (L-i-k)%2 == 0)


def compare():
    for L in (2,4,6):
        samples = positive = extra = 0
        for e in (0,1,2):
            for r in (0,1,2):
                for tail in partitions(r,2):
                    h = L+5+r
                    v = h+2-e
                    b = 2*(h+v)-L-1
                    for theta in partitions(v,2):
                        a = top_strings(tail,theta,L)
                        loss = predicted(e,a)
                        previous = correction((h-r,)+tail, theta, L)
                        assert loss == previous, (e,L,tail,theta,loss,previous)
                        samples += 1
                        positive += loss > 0
                        extra += (v < 2*L+11 and loss > 0)
        print(f"L={L} comparisons={samples} positive={positive} "
              f"positive below previous threshold={extra}")


if __name__ == "__main__":
    compare()
    for L in (2,4,6,8):
        v = L+8
        a = top_strings((),(v,),L)
        print("L",L,"top multiplicities",a,"loss",predicted(0,a))
