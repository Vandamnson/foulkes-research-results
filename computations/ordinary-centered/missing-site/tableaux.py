"""Check the exact baseline, extra exclusions and finite top-row corrections."""
from functools import lru_cache


@lru_cache(None)
def parts(n):
    if n<0:
        return ()
    if n==0:
        return ((),)
    return tuple((i,)+rest for i in range(n,0,-1)
                 for rest in parts(n-i) if not rest or rest[0]<=i)


def head(p):
    return p[0] if p else 0


def pairs(n,c):
    return ((a,b) for i in range(n+1) for a in parts(n-i)
            for b in parts(i) if len(b)<=c)


def no_ones(p):
    return not p or p[-1]>=2


def target(n,c):
    if c<=1:
        return sum(1 for p in parts(n) if len(p)>1 and no_ones(p) and p[0]==p[1])
    return sum(1 for a,b in pairs(n,n) if b and no_ones(a) and no_ones(b) and head(a)<c)


def gaussian(X,c):
    total = base = further = 0
    for m in range(X+1):
        for a,b in pairs(X-m,c):
            if not no_ones(a):
                continue
            total += 1
            base += head(a)<=m+c and head(b)<=m and (c>0 or m>=2)
            further += (head(a)<=m+c and head(b)==m+1) if c else head(a)==m+1
    assert total-base==sum(1 for _ in pairs(X-1,c))
    assert further==target(X+1,c)


def lower(shape,budget,p=()):
    if len(p)==sum(shape):
        yield p
        return
    rem = len(p)
    for i,n in enumerate(shape):
        if rem<n:
            lo = p[-1] if rem else 1
            if i:
                lo = max(lo,p[-shape[i-1]]+1)
            for x in range(lo,budget+1):
                yield from lower(shape,budget-x,p+(x,))
            return
        rem -= n


def valid(a,b,shape,n):
    k = n-sum(shape)
    if len(a)>k:
        return False
    top = (0,)*(k-len(a))+a[::-1]
    return all(top[j]<b[j] for j in range(head(shape)))


@lru_cache(None)
def finite(n,shape,t,d):
    unres = true = charge = 0
    for b in lower(shape,t):
        for a in parts(t-sum(b)):
            if max(head(a),max(b,default=0))>=d:
                unres += 1
                true += valid(a,b,shape,n)
                charge += len(a)>n-sum(shape)-head(shape)
    assert true<=unres<=true+charge
    return unres,true,charge


if __name__=="__main__":
    assert __debug__
    count = 0
    for X in range(2,21):
        for c in range(9):
            gaussian(X,c)
            count += 1
    print("baseline and extra counts",count)
    count = losses = subtracted = 0
    for N in (6,8,11):
        for K in (11,13,15):
            for c in range(N//2+1):
                for shape in parts(c):
                    R0,R,err = finite(N,shape,K-1,0)
                    assert R0-err<=R
                    losses += int(R0!=R)
                    for e in range(max(c,1),N//2+1):
                        for m in range(K+1):
                            t = K-m
                            d = m+e+1 if (N+1)*(m+e)>=2*t-1 else 0
                            u,v,_ = finite(N+1,shape,t,d)
                            u1,v1,debit = finite(N+1,shape,t-1,d)
                            assert 0<=v-v1<=u-u1+debit
                            subtracted += int(u1!=v1)
                            count += 1
    print("finite signed terms",count,"top-row losses",losses,
          "subtracted degrees with invalid tableaux",subtracted)
