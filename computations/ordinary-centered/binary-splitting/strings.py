"""Binary character utilities and exact checks of the splitting identity."""
from functools import cache
from collections import Counter
from math import comb, prod

def add(*terms):
    z = Counter()
    for f in terms:
        z.update(f)
    return {i:v for i,v in z.items() if v}

def shift(f,t,c=1):
    return {i+t:c*v for i,v in f.items() if c*v}

def mul(*fs):
    out = {0:1}
    for f in fs:
        z = Counter()
        for u,v in out.items():
            for j,k in f.items():
                z[u+j] += v*k
        out = {i:v for i,v in z.items() if v}
    return out

def string(r,t=0):
    """(q^t - q^(t+r))/(1-q), allowing negative r."""
    return {j:1 if r>0 else -1 for j in range(min(t,t+r),max(t,t+r))}

def highest(f,degree):
    assert all(0<=j<=degree and f.get(degree-j,0)==v for j,v in f.items())
    return {j:f.get(j,0)-f.get(j-1,0) for j in range(degree//2+1)
            if f.get(j,0)!=f.get(j-1,0)}

def positive(f,degree):
    out = highest(f,degree)
    assert all(v>=0 for v in out.values()), (degree,out)
    return out

@cache
def gaussian(a,n):
    """Sym^n Sym^a, using a recurrence that removes the last level."""
    if min(a,n)<0:
        return {}
    if a*n==0:
        return {0:1}
    return add(gaussian(a-1,n),shift(gaussian(a,n-1),a))

@cache
def module(a,u,g,c,t):
    return mul(gaussian(a,g+c+t),*(string(v+c+t+1) for v in range(u)))

def group(a,u,g,c,d):
    return add(*(mul(module(a,u,g,c,t),string((a+u+1)*(d-1-t)-t,t))
                 for t in range(d)))

def checks():
    total = strict = zero = 0
    for a in range(1,10):
        for g in range(1,7):
            for u in range(g):
                for c in range(0 if u else -g,5):
                    deg = a*(g+c)+u*c+u*(u-1)//2
                    for d in range(1,a+2):
                        f = group(a,u,g,c,d)
                        n = deg+(a+u+1)*(d-1)-1
                        m = positive(f,n)
                        total += 1
                        strict += bool(m)
                        zero += not m
                        if u==0 and g+c==0:
                            assert not m
                        if d==2:
                            assert sum(f.values()) == ((a+u+1)*sum(module(a,u,g,c,0).values())
                                                       - sum(module(a,u,g,c,1).values()))
                            if u==0:
                                assert bool(m)==(g+c>0)
    print("Binary groups",total,"nonzero",strict,"zero",zero)
    for values in [(5,0,1,0,3),(4,1,2,0,4),(2,2,4,1,3)]:
        a,u,g,c,d = values
        f = group(*values)
        n = a*(g+c)+u*c+u*(u-1)//2+(a+u+1)*(d-1)-1
        print(values,"degree",n,"multiplicities by second part",positive(f,n))
    # Sharp failure of the degree-zero generation argument outside its domain.
    a,u,g,c,d = 4,1,2,-1,2
    assert not module(a,u,g,c,0)
    assert group(a,u,g,c,d)==shift(module(a,u,g,c,1),0,-1)
    print("Boundary beyond c=0 at u=1 gives dimension",sum(group(a,u,g,c,d).values()))
if __name__=="__main__":
    checks()
