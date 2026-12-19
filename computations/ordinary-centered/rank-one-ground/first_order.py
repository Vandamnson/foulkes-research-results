"""Source quotient by the square of the one-letter ground. Track the
constant and first-order coefficients together in an integer kernel.
"""
from collections import Counter
from itertools import product
from residual import kernel
assert __debug__


def vectors(sigma,theta,c):
    p = 1+len(sigma)
    g = c-2-sum(sigma)+sum(theta)
    assert g>=0
    gen = []
    for small in product(*(range(i+1) for i in sigma+theta)):
        j = 1+sum(small[p-1:])-sum(small[:p-1])
        if j>=0 and any(small):
            gen.append((j,)+small)
    def visit(start,rem,k):
        if not any(rem):
            if k in (0,1):
                yield ((1,)+(0,)*len(rem),)*k
            return
        for l in range(start,len(gen)):
            m = gen[l]
            if m[0]>k or any(i<j for i,j in zip(rem,m[1:])):
                continue
            sub = tuple(i-j for i,j in zip(rem,m[1:]))
            for rest in visit(l,sub,k-m[0]):
                yield (m,)+rest
    return [{tuple(sorted(mon)):1} for mon in visit(0,sigma+theta,g)]


def operate(f,i,j,contract):
    out = Counter()
    for mon,v in f.items():
        for m,q in Counter(mon).items():
            if not m[j] or contract and not m[i]:
                continue
            a = list(m)
            a[i] += -1 if contract else 1
            a[j] -= 1
            rest = list(mon)
            rest.remove(m)
            if not any(a[1:]) and tuple(a) in rest:
                continue
            out[tuple(sorted(rest+[tuple(a)]))] += v*q*m[j]*(m[i] if contract else 1)
    return {k:v for k,v in out.items() if v}


def source(sigma,theta,c):
    p = 1+len(sigma)
    n = p+len(theta)
    cols = vectors(sigma,theta,c)
    for j in range(p,n):
        for i in range(p):
            cols = kernel(cols,lambda f:operate(f,i,j,True))
    for j in (*range(1,p),*range(p+1,n)):
        cols = kernel(cols,lambda f:operate(f,j-1,j,False))
    return len(cols)


if __name__=="__main__":
    for c in range(6,19,2):
        print(c,source((3,),(5,),c))
