"""Exact finite tests of the branching, moments, and trace formula.

Python 3.10+, standard library.  No test of an asymptotic cutoff.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import factorial, prod

assert __debug__


def pts(total, cap, k):
    if not k:
        if not total:
            yield ()
        return
    for h in range(min(total, cap), (total+k-1)//k-1, -1):
        for x in pts(total-h, h, k-1):
            yield (h,)+x


@cache
def dim(x):
    return int(prod(Q(a-b+j-i, j-i) for i,a in enumerate(x)
                    for j,b in enumerate(x) if i<j))


@cache
def info(x):
    n=len(x)
    d=Q(sum(x), n)
    L=sum((r-d)**2 for r in x)
    R=sum((n-1-2*i)*r for i,r in enumerate(x))
    v=(L+R)/(n*n-1)
    assert R==sum((x[i]-x[i+1])*(i+1)*(n-i-1) for i in range(n-1))
    assert R==sum(a-b for i,a in enumerate(x) for b in x[i+1:])
    # The two pieces of the quadratic term on a traceless unit HS test.
    assert (Q(R,2*(n*n-1))+Q(sum((a-b)**2 for a in x for b in x),
                             4*n*(n*n-1)))==v/2
    return d,L,R,v


def branch(x):
    return product(*(range(b,a+1) for a,b in zip(x,x[1:])))


@cache
def ordered(x,d):
    if len(x)==1:
        return int(x==(d,))
    return sum(ordered(y,d) for y in branch(x) if sum(y)==sum(x)-d)


def moments():
    rows=steps=0
    largest=Q(0)
    for n in range(3,9):
        for size in range(20):
            for x in pts(size,size,n):
                rows+=1
                d,L,R,v=info(x)
                D=dim(x)
                z0=z1=z2=s1=s2=Q()
                for y in branch(x):
                    steps+=1
                    p=Q(dim(y),D)
                    s=size-sum(y)-d
                    z0+=p
                    z1+=p*s
                    z2+=p*s*s
                    u=info(y)[3]
                    s1+=p*u
                    s2+=p*(u-v)**2
                    # Exact eigenvalue of F_jj from the Casimir identity.
                    last=size-sum(y)
                    cj=(n*n-1)*v+Q(size*size,n)
                    cy=((n-1)**2-1)*u+Q(sum(y)**2,n-1)
                    F=(cj-cy-size+n*last+last*last)/2
                    assert 0<=F<=(x[0]+n)**2
                assert z0==1 and z1==0 and z2==v*Q(n-1,n) and s1==v
                largest=max(largest,s2*Q(n**5,(x[0]+n)**4))
    print('Moments:',rows,'labels and',steps,'interlacing pairs')
    print('Largest normalized variance in (4) on this grid:',largest)


def addpower(lam,k):
    # Multiplication by a power sum via a Weyl numerator.
    n=len(lam)
    r=[z+n-i-1 for i,z in enumerate(lam)]
    for i in range(n):
        t=r[i]+k
        if t in r:
            continue
        j=i
        while j>0 and r[j-1]<t:
            j-=1
        a=r[:j]+[t]+r[j:i]+r[i+1:]
        yield tuple(x+i+1-n for i,x in enumerate(a)),(-1)**(i-j)


def z(cls):
    return prod(x**r*factorial(r) for x,r in Counter(cls).items() if x)


@cache
def cycle(n,d,cls):
    # Character of a fixed permutation in ordered degree d.
    if not cls:
        return {(0,)*n:1}
    f=cycle(n,d,cls[1:])
    ans=Counter()
    for t in pts(d,d,d):
        g=f
        for j in t:
            if not j:
                break
            h=Counter()
            for lam,v in g.items():
                for u,s in addpower(lam,cls[0]*j):
                    h[u]+=v*s
            g=h
        for x,v in g.items():
            ans[x]+=v*(factorial(d)//z(t))
    assert all(u%factorial(d)==0 for u in ans.values())
    return {x:u//factorial(d) for x,u in ans.items() if u}


def multisets(n,d):
    # All torus weights on unordered n-tuples of degree-d monomials.
    h=[Counter() for _ in range(n+1)]
    h[0][(0,)*n]=1
    for w in product(range(d+1),repeat=n):
        if sum(w)==d:
            for r in range(1,n+1):
                for u,v in h[r-1].items():
                    h[r][tuple(a+b for a,b in zip(u,w))]+=v
    # Apply the alternant using root factors.
    f=h[-1]
    for i in range(n):
        for j in range(i+1,n):
            g=Counter(f)
            for x,v in f.items():
                y=list(x)
                y[i]-=1
                y[j]+=1
                if y[i]>=-(n-i-1):
                    g[tuple(y)]-=v
            f={x:v for x,v in g.items() if v}
    return {x:v for x,v in f.items() if all(a>=b for a,b in zip(x,x[1:])) and min(x)>=0}


def compare(n,d):
    classes=[tuple(k for k in t if k) for t in pts(n,n,n)]
    trace={t:cycle(n,d,t) for t in classes}
    predicted=Counter()
    for t,f in trace.items():
        for x,c in f.items():
            predicted[x]+=c*Q(1,z(t))
    actual=multisets(n,d)
    count=0
    for x in pts(n*d,n*d,n):
        count+=1
        assert predicted[x]==actual.get(x,0)
        K=ordered(x,d)
        assert K==trace[(1,)*n].get(x,0)
        # For a transposition, the balanced trace equals the alternating
        # sum over all weights on the corresponding two-slot line.
        val=0
        for y in branch(x):
            for a in branch(y):
                if sum(a)==(n-2)*d:
                    val+=(-1)**(sum(y)-sum(a))*ordered(a,d)
        assert val==trace[(2,)+(1,)*(n-2)].get(x,0)
        assert all(abs(f.get(x,0))<=K for f in trace.values())
    print('Slots',n,'degree',d,'all',count,'partitions verified,',len(actual),'nonzero')
    cycle.cache_clear()


if __name__=='__main__':
    moments()
    for n,d in [(3,4),(4,3),(4,5),(5,4),(5,3)]:
        compare(n,d)

