"""Exact exterior arithmetic for the polynomial in equation (36)."""
from collections import Counter
from itertools import combinations
from math import factorial
from random import Random
from coefficients import ordinary


def exterior(a,b):
    c = Counter()
    for I,v in a.items():
        for J,w in b.items():
            if not v or not w or set(I).intersection(J):
                continue
            sign = (-1)**sum(i>j for i in I for j in J)
            c[tuple(sorted(I+J))] += sign*v*w
    return {key:v for key,v in c.items() if v}


def ratio(w,k,m):
    n,e = 2*k*m+1,2*k+2
    phi = [(-1)**i*w.get(tuple(j for j in range(e) if i!=j),0) if i<e else 0
           for i in range(n)]
    assert any(phi)
    B = Counter()
    for I,v in w.items():
        for j,i in enumerate(I):
            B[I[:j]+I[j+1:]] += (-1)**j*v*phi[i]
    H = {():1}
    for _ in range(m):
        H = exterior(H,B)
    vals = [(-1)**i*H.get(tuple(j for j in range(n) if i!=j),0) for i in range(n)]
    idx = next(i for i,v in enumerate(phi) if v)
    R,rem = divmod(vals[idx],phi[idx])
    assert rem==0 and all(x==R*y for x,y in zip(vals,phi))
    return R


def shear(w,i,j,u):
    # Replace e_j by e_j+u e_i.
    ans = Counter(w)
    for I,v in w.items():
        if j in I and i not in I:
            sign = (-1)**sum(min(i,j)<k<max(i,j) for k in I)
            ans[tuple(sorted(i if z==j else z for z in I))] += sign*u*v
    return {key:v for key,v in ans.items() if v}


def example(k,m):
    n,e = 2*k*m+1,2*k+2
    assert n-e>=m
    z = e-1
    p = tuple(range(z))
    free = list(p)+list(range(e+m,n))
    terms = {p:1}
    for i in range(m):
        group = tuple(sorted([e+i]+free[i*(2*k-1):(i+1)*(2*k-1)]))
        terms.update(exterior({(z,):1},{group:1}))
    R = ratio(terms,k,m)
    assert abs(R)==factorial(m)
    for i,j in [(e,0),(n-1,z),(z,1)]:
        terms = shear(terms,i,j,-3)
        assert ratio(terms,k,m)==R
    for j in [0,n-1]:
        new = {I:v*(2 if j in I else 1) for I,v in terms.items()}
        assert ratio(new,k,m)==R*(2**m if j<e else 2)
    print(k,m,n,e,'|',abs(R))


def dense():
    rng = Random(2882)
    count = 0
    for k,m in [(1,3),(1,4),(2,2)]:
        n,e = 2*k*m+1,2*k+2
        for _ in range(4):
            terms = {I:rng.randrange(-2,3) for I in combinations(range(n),2*k+1)}
            R = ratio(terms,k,m)
            count += R!=0
            for i,j in [(e,0),(n-1,e-1),(e-1,0)]:
                assert ratio(shear(terms,i,j,2),k,m)==R
            assert ratio({I:2*v for I,v in terms.items()},k,m)==2**(2*m-1)*R
    print('nonzero evaluations on 12 dense tests',count)


if __name__=='__main__':
    assert __debug__
    print('k m n e | absolute value')
    for k,m in [(1,3),(1,4),(2,2),(2,3),(2,4),(2,5),(3,3),(4,4)]:
        example(k,m)
    dense()
    assert ordinary(4,6,(9,3,3))==1
    assert ordinary(6,4,(9,3,3))==2
    print('s=2 ordinary coefficients',1,2)
    for s in (2,4):
        tail = (s+3,)*(s-1)+(s-1,)*s
        small = ordinary(2*s+2,s,tail)
        print('smaller construction coefficient s',s,'value',small)
        assert small==int(s==4)
