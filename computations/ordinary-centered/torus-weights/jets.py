"""Exact cubic Hessian covariant and its derivative at xyz."""
from collections import Counter
from itertools import permutations, product
from random import Random

O=(0,0,0)
axes=tuple(tuple(int(j==i) for j in range(3)) for i in range(3))
perms=tuple(permutations(range(3)))


def sign(p):
    return (-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))


def add(*seq):
    ans=Counter()
    for poly in seq:
        ans.update(poly)
    return {a:b for a,b in ans.items() if b}


def scale(a,p):
    return {k:a*b for k,b in p.items() if a*b}


def mul(*seq):
    p={O:1}
    for q in seq:
        r=Counter()
        for u,a in p.items():
            for v,b in q.items():
                r[tuple(i+j for i,j in zip(u,v))]+=a*b
        p=add(r)
    return p


def diff(p,i):
    return {tuple(a-b for a,b in zip(k,axes[i])):v*k[i]
            for k,v in p.items() if k[i]}


def cov(f):
    h=[[diff(diff(f,i),j) for j in range(3)] for i in range(3)]
    return add(scale(-2,f),*(scale(sign(p),mul(*(h[i][p[i]] for i in range(3)))) for p in perms))


def transform(f,g):
    cols=[{axes[i]:g[i][j] for i in range(3)} for j in range(3)]
    return add(*(scale(v,mul(*(cols[i] for i in range(3) for _ in range(a[i]))))
                 for a,v in f.items()))


basis=[k for k in product(range(4),repeat=3) if sum(k)==3]
f0={(1,1,1):1}
assert cov(f0)=={}
for k in basis:
    # 12 times the derivative at 0 for a polynomial of degree at most 3.
    v=add(*(scale(w,cov(add(f0,{k:t}))) for t,w in [(-2,1),(-1,-8),(1,8),(2,-1)]))
    coefficient={1:4,2:0,3:-8}[max(k)]
    assert v==scale(12*coefficient,{k:1})
    print(k,'derivative multiplier',coefficient)
gen=Random(391)
done=0
while done<100:
    g=[[gen.randint(-2,2) for _ in range(3)] for _ in range(3)]
    det=sum(sign(p)*g[0][p[0]]*g[1][p[1]]*g[2][p[2]] for p in perms)
    if not det:
        continue
    f={k:gen.randint(-4,4) for k in basis}
    # H(gf)=det(g)^2 gH(f), before including the determinant twist.
    assert add(cov(transform(f,g)),scale(2,transform(f,g)))==scale(
        det**2,transform(add(cov(f),scale(2,f)),g))
    assert cov(scale(-1,f))==scale(-1,cov(f))
    done+=1
print("integer changes of basis verified:",done)
