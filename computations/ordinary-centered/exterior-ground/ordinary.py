"""Test the singleton lower bound against full ordinary plethysms."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product


@cache
def monos(j,t):
    return tuple(tuple(w.count(i) for i in range(j))
                 for w in combinations_with_replacement(range(j),t))


@cache
def shifts(j):
    return [(tuple(k-i for i,k in enumerate(p)),
             (-1)**sum(z>x for i,z in enumerate(p) for x in p[i+1:]))
            for p in permutations(range(j))]


@cache
def wt(n,t,eps,x):
    if x[-1]<0:
        return 0
    assert sum(x) == n*t
    if n<=1:
        return 1
    total = 0
    for alpha in monos(len(x),t):
        for k in range(1,n+1):
            y = tuple(a-k*b for a,b in zip(x,alpha))
            if min(y)<0:
                break
            total += eps**(k-1)*wt(n-k,t,eps,tuple(sorted(y,reverse=True)))
    assert total>=0 and total%n==0
    return total//n


def schur(n,t,eps,label,extra):
    total = 0
    for shift,sgn in shifts(len(label)):
        b = tuple(x+y for x,y in zip(shift,label))
        for z,m in extra.items():
            x = tuple(sorted((u-v for u,v in zip(b,z)),reverse=True))
            total += sgn*m*wt(n,t,eps,x)
    assert total>=0
    return total


def tail(j,t,eps,shape):
    # The only nonempty shapes in this test are (1), (2), (1,1).
    assert sum(shape) <= 2
    if shape == (1,1):
        eps = -eps
    choose = combinations if eps < 0 else combinations_with_replacement
    if not shape:
        return {(0,)*j:1}
    return Counter(tuple(map(sum,zip(*a))) for a in choose(monos(j,t),sum(shape)))


def lower(j,n,c,sigma,theta,delta):
    eps = (-1)**c
    label = (c,)*(j-len(delta))+tuple(c-i for i in reversed(delta))
    def capacity(sign):
        left,right = sigma,theta
        if sign == -1:
            if not left:
                return 0
            left = (1,) if sum(left)==2 else ()
        if sign == 1:
            if not right:
                return 0
            right = (1,) if sum(right)==2 else ()
        count = n-sum(left)-sum(right)
        if count < 0:
            return 0
        aux = monos(j, int(sign!=0))
        z = tail(j,j-1,eps,left)
        x = tail(j,j+1,eps,right)
        out = Counter()
        for a,b,r in product(z,x,aux):
            k = tuple(l+m+sign*t for l,m,t in zip(a,b,r))
            out[k] += z[a]*x[b]
        return schur(count,j,eps,label,out)
    return max(0,capacity(0)-capacity(-1)-capacity(1))


def pairs(b,s):
    a = b-1
    c = b+s
    labels = [(),(1,),(2,),(1,1)]
    for sigma,theta in product(labels,repeat=2):
        rest = a-s-len(sigma)-len(theta)
        if rest<0:
            continue
        e = s*(s+1)+sum(sigma)-sum(theta)
        # Use one, two or three nonzero short parts, as evenly as possible.
        for k in range(1,s+1):
            delta = tuple(e//k+int(i<e%k) for i in range(k))
            if delta[0]>=c or delta[0]>c-max(sigma,default=0):
                continue
            lam = (tuple(c+i for i in theta)+(c,)*rest
                   +tuple(c-i for i in reversed(sigma))+delta)
            assert sum(lam)==a*b and sorted(lam,reverse=True)==list(lam)
            zero = {(0,)*len(lam):1}
            S = schur(a,b,1,lam,zero)
            T = schur(b,a,1,lam,zero)
            x = lower(s,a,c,sigma,theta,delta)
            y = lower(s+1,b,c,sigma,theta,delta)
            assert x<=S<=T and y<=T
            yield lam,sigma,theta,x,S,y,T


if __name__ == "__main__":
    print("b s sign cases positive-S positive-S-bound positive-T-bound T-bound>=S>0")
    for b in [5,6,7]:
        for s in [2,3]:
            vals = list(pairs(b,s))
            print(b,s,(-1)**(b+s),len(vals),
                  *(sum(row[i]>0 for row in vals) for i in (4,3,5)),
                  sum(y>=S>0 for _,_,_,x,S,y,T in vals))
            if vals:
                best = max(vals, key=lambda row:(row[5]>=row[4]>0,row[5]))
                print("sample (lambda, deficit, excess, S-bound, S, T-bound, T)", best)
        wt.cache_clear()
