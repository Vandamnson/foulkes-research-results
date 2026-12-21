"""Test the original map together with the highest-weight equations in small weights."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from fractions import Fraction as Q
from selection import cost
assert __debug__


def terms(b, wt):
    for tail in product(*(range(min(b,c)+1) for c in wt[1:])):
        i = b-sum(tail)
        if 0<=i<=wt[0]:
            yield (i,)+tail


def sub(w,v):
    return tuple(x-y for x,y in zip(w,v))


def basis(a,b,wt):
    if a==1:
        yield (wt,)
        return
    def gen(k,w,cap):
        if k==1:
            if w<=cap:
                yield (w,)
            return
        for v in terms(b,w):
            if v>cap or v[0]*k<w[0]:
                continue
            for rest in gen(k-1,sub(w,v),v):
                yield (v,)+rest
    yield from gen(a,wt,(b,)+(0,)*(len(wt)-1))


@lru_cache(None)
def weight(a,b,wt,cap):
    if min(wt)<0:
        return 0
    if a==1:
        return int(wt<=cap)
    return sum(weight(a-1,b,sub(wt,v),v) for v in terms(b,wt)
               if v<=cap and v[0]*a>=wt[0])


def multiplicity(a,b,wt):
    # Weyl alternant. Shift lambda_i by pi(i)-i.
    total = 0
    n = len(wt)
    cap = (b,)+(0,)*(n-1)
    for pi in permutations(range(n)):
        odd = sum(x>y for i,x in enumerate(pi) for y in pi[i+1:])%2
        w = tuple(x-i+pi[i] for i,x in enumerate(wt))
        total += (-1)**odd*weight(a,b,tuple(sorted(w,reverse=True)),cap)
    return total


def column(P,g):
    # Source and target bases are normalized orbit sums.
    m = len(P[0])
    out = Counter()
    for j,v in enumerate(P):
        for i in range(1,m):
            if not v[i]:
                continue
            z = list(v)
            z[i] -= 1
            z[i-1] += 1
            out[i,tuple(sorted(P[:j]+(tuple(z),)+P[j+1:]))] += v[i]
    # Keep a separate state for every ordered receiver. Symmetrize at the end.
    states = {((),((0,)*m,)*g):1}
    for v in P:
        choices = Counter()
        for deltas in product(range(m),repeat=g):
            w = list(v)
            coeff = 1
            for i in deltas:
                coeff *= w[i]
                w[i] -= 1
            if coeff:
                choices[tuple(w),deltas] += coeff
        more = Counter()
        for (old,receivers),c in states.items():
            for (w,deltas),d in choices.items():
                added = tuple(tuple(x+(i==j) for j,x in enumerate(u))
                              for i,u in zip(deltas,receivers))
                more[tuple(sorted(old+(w,))),added] += c*d
        states = more
    for (old,receivers),c in states.items():
        out[0,tuple(sorted(old+receivers))] += c
    return out


def rank(a,g,wt,L):
    b = a+g
    assert sum(wt)==a*b and wt[1]<=a and len(wt)<=a
    assert L+g<a and Q(a+1,a-L+1)**g<2
    assert all(sum((wt+(0,)*(a-len(wt)))[-l:])>cost(g,l)
               for l in range(L+1,L+g+1))
    src = multiplicity(a,b,wt)
    dst = multiplicity(b,a,wt)
    assert 0<src<=dst
    prime = 1000003
    assert all(prime%i for i in range(2,1001))
    pivots = {}
    count = 0
    for P in basis(a,b,wt):
        count += 1
        r = {t:c%prime for t,c in column(P,g).items() if c%prime}
        while r:
            # Use raising rows before transfer rows.
            k = max(r)
            v = r[k]
            if k not in pivots:
                d = pow(v,-1,prime)
                pivots[k] = {t:(d*c)%prime for t,c in r.items()}
                break
            for t,c in pivots[k].items():
                value = (r.get(t,0)-v*c)%prime
                if value:
                    r[t] = value
                else:
                    r.pop(t,None)
        else:
            raise AssertionError((P,wt))
    assert len(pivots)==count==weight(a,b,wt,(b,)+(0,)*(len(wt)-1))
    only_transfer = sum(k[0]==0 for k in pivots)
    assert only_transfer==src
    print("a b weight L",a,b,wt,L,"multiplicities",src,dst,
          "weight dimension and stacked rank",count,"transfer pivots",only_transfer)


if __name__=="__main__":
    for v in ((3,1,(8,2,2),1),(4,1,(12,4,4),1),(4,1,(14,2,2,2),1),
              (4,2,(12,4,4,4),1),(5,1,(18,4,4,4),2)):
        rank(*v)
