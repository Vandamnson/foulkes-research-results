"""Boundary cases for e=a-2,a-1 by mixed characters at determinant shift b."""
from itertools import permutations, product
from collections import Counter, defaultdict


def shifts(n):
    for p in permutations(range(n)):
        sign = (-1)**sum(v>u for i,v in enumerate(p) for u in p[i+1:])
        yield tuple(v-i for i,v in enumerate(p)),sign


def requests(X,Y):
    # Weyl denominators and one factor per contraction.
    ans = Counter()
    for (u,s),(v,t) in product(shifts(len(X)),shifts(len(Y))):
        ans[tuple(x+y for x,y in zip(X+Y,u+v))] += s*t
    for i in range(len(X)):
        for j in range(len(Y)):
            for key,value in list(ans.items()):
                k = list(key)
                k[i] -= 1
                k[j+len(X)] -= 1
                ans[tuple(k)] -= value
    return {k:v for k,v in ans.items() if min(k)>=0 and v}


def count(b,c):
    # At each site, total negative degree = total positive degree + c.
    n = b-1+c
    req = []
    for i,X in enumerate([(b-2,1),(b-1,1)]):
        Y = ((b,) if c else ())+(b-1,)+((1,) if i else ())
        req.append(requests(X,Y))
        assert n >= len(X)+len(Y)
    keys = set().union(*req)
    upper = (max(x[0]+x[1] for x in keys),max(x[1] for x in keys),
             max(x[3] if len(x)>3 else 0 for x in keys),
             max(x[4] if len(x)>4 else 0 for x in keys))
    # With fixed site count y_1 is recovered from total degree.
    A = [defaultdict(int) for _ in range(n+1)]
    A[0][(0,0,0,0)] = 1
    for t in range(upper[0]+1):
        for x in range(min(t,upper[1])+1):
            for y in range(min(t+c,upper[2])+1):
                for z in range(min(t+c-y,upper[3])+1):
                    # Exterior site choice for odd b, symmetric otherwise.
                    for p in (range(n-1,-1,-1) if b%2 else range(n)):
                        other = A[p+1]
                        for (h,j,u,v),coef in A[p].items():
                            if h+t<=upper[0] and j+x<=upper[1] and u+y<=upper[2] and v+z<=upper[3]:
                                other[(h+t,j+x,u+y,v+z)] += coef
    out = []
    for table in req:
        a = 0
        for key,s in table.items():
            assert sum(key[2:])-sum(key[:2])==n*c
            u,v,w,y,z = key+(0,)*(5-len(key))
            a += s*A[n].get((u+v,v,y,z),0)
        assert a>=0
        out.append(a)
    return out


for b in range(5,23):
    S,T = count(b,0),count(b,1)
    assert all(t>=s for s,t in zip(S,T))
    print('b =',b,'(source,target) at e=a-2,a-1',list(zip(S,T)))
