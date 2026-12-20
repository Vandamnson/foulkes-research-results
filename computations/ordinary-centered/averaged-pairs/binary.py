"""Direct binary tensor tests of (20), with exact rational arithmetic."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, factorial, prod
from flags import reduce_column


def profiles(n,d,m):
    if not n:
        if d==0:
            yield ()
        return
    for i in range(min(d,m),-1,-1):
        if i*n>=d:
            for tail in profiles(n-1,d-i,i):
                yield (i,)+tail


def ordered(w):
    return tuple(sorted(w,reverse=True))


@cache
def split(w,b,k):
    # Counts for k ordered transversal columns, sorted after separation.
    if k==0:
        return {(w,()):1}
    out = Counter()
    for bits in product(*(range(int(t==b),1+int(t>0)) for t in w)):
        v = ordered(t-u for t,u in zip(w,bits))
        c = prod(t if u else b-t for t,u in zip(w,bits))
        for (rest,cols),r in split(v,b-1,k-1).items():
            out[rest,ordered(cols+(sum(bits),))] += c*r
    assert sum(out.values())==(factorial(b)//factorial(b-k))**len(w)
    return out


def op(vec,m,step):
    out = Counter()
    for v,c in vec.items():
        for i,t in enumerate(v):
            u = t if step==-1 else m-t
            if u:
                out[ordered(v[:i]+(t+step,)+v[i+1:])] += c*u
    return {z:c for z,c in out.items() if c}


@cache
def weighted(w,t):
    # Interpolate on the eigenvalues of E21 E12 in the retained square.
    a,d = len(w),sum(w)
    eig = [(d-r)*(a*a-d-r+1) for r in range(min(d,a*a-d)+1)]
    out = Counter()
    for r,x in enumerate(eig):
        v = {w:F(1)}
        for y in eig:
            if x==y:
                continue
            u = op(op(v,a,-1),a,1)
            v = {k:(u.get(k,0)-y*v.get(k,0))/F(x-y) for k in u.keys()|v.keys()}
        for z,c in v.items():
            out[z] += t**(a*a//2-r)*c
    if t==1:
        assert out==Counter({w:1})
    return out


def image(w,b,t):
    out = Counter()
    a = len(w)
    for (v,cols),c in split(w,b,b-a).items():
        for z,u in weighted(v,t).items():
            out[ordered(z+cols)] += c*u
    return {k:v for k,v in out.items() if v}


def canonical(w,b):
    return {k:c for (v,k),c in split(w,b,b).items()}


def norm(w,a):
    return F(prod(factorial(v) for v in Counter(w).values()),
             factorial(len(w))*prod(comb(a,t) for t in w))


def rank(cols):
    from math import lcm
    pivots = {}
    for col in cols:
        z = lcm(*(v.denominator for v in col.values()))
        reduce_column(pivots,{k:int(z*v) for k,v in col.items() if v})
    return len(pivots)


def test(a,b,d):
    inp = list(profiles(a,d,b))
    C = [canonical(w,b) for w in inp]
    T = [image(w,b,F(1)) for w in inp]
    L = [image(w,b,F(1,37)) for w in inp]
    for left in (T,L):
        cross = [[sum(r*z.get(k,0)*norm(k,a) for k,r in y.items())
                  for z in left] for y in C]
        assert cross==list(map(list,zip(*cross)))
    n = len(inp)
    assert rank(C)==n  # a check in this particular binary range
    if d<=a:
        assert rank(L)==n
    if d==b==a+1:
        assert rank(T)<n
    return n,rank(T),rank(L)


if __name__=='__main__':
    print('a b weights through a (total dimensions), ranks at second weight b')
    print('                    dimension  t=1  t=1/37')
    for a,b in [(3,4),(3,5),(3,7),(4,5),(4,6),(5,6),(5,7)]:
        total = sum(test(a,b,d)[0] for d in range(a+1))
        print(a,b,total,'             ',*test(a,b,b))
    print('Both cross products symmetric in every weight tested.')
