"""Check the compressed inverse by a finite inverse for the transfer itself."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial,prod
assert __debug__

def clean(v):
    return {m:c for m,c in v.items() if c}

def change(t,i,j):
    a=list(t)
    a[i]+=1
    a[j]-=1
    return tuple(a)

def move(v,i,j):
    out=Counter()
    for m,c in v.items():
        for l in range(3):
            k=3*j+l
            if m[k]:
                out[change(m,3*i+l,k)]+=m[k]*c
    return clean(out)

def add(v,w,c):
    for m,b in w.items():
        v[m]+=c*b

def flip(v):
    return {m[6:]+m[3:6]+m[:3]:c for m,c in v.items()}

def inverse(d,v):
    # With E from y to u, R in reverse, use the sum
    # (-1)^j R^(j+1) E^j / (j+1)!^2, then swap. Verify by multiplication.
    f=v
    T=Counter()
    scale=factorial(d)**2
    for j in range(d):
        if not f:
            break
        g=f
        for _ in range(j+1):
            g=move(g,2,0)
        add(T,g,(-1)**j*(scale//(factorial(j+1)**2)))
        f=move(f,0,2)
    sol=flip(clean(T))
    assert move(flip(sol),0,2)=={m:scale*c for m,c in v.items()}
    return sol,scale

def minor(v,n):
    out=Counter()
    for p in permutations(range(n)):
        sign=(-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
        for m,c in v.items():
            w=list(m)
            for i,k in enumerate(p):
                w[3*i+k]+=1
            out[tuple(w)]+=sign*c
    return clean(out)

def dot(v,w):
    return sum(c*w.get(m,0)*prod(factorial(x) for x in m) for m,c in v.items())

def check(d):
    answers=[]
    for t in range(d):
        m=d-t
        v={(0,)*6+(m-1,0,0):1}
        for _ in range(m):
            v=minor(v,2)
        for _ in range(t):
            v=minor(v,3)
        assert v and not move(v,0,1) and not move(v,1,0)
        w,c=inverse(d,v)
        z=Fraction(dot(v,w),c*dot(v,v))
        assert z==Fraction(2*(-1)**t*(m%2),m*(m+1))
        if d%2==0:
            assert z<=0
        answers.append(str(z))
    print('d',d,'compressed scalars by t',*answers,flush=True)

if __name__=='__main__':
    for d in range(2,11):
        check(d)
