"""Exact tests for the centered restriction and the unitary trace bound."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations, product
from math import comb, factorial, gcd, prod

assert __debug__


def parts(size, length, maximum=None):
    if size==0:
        yield ()
    elif length:
        for x in range(min(size,maximum or size),0,-1):
            if x*length>=size:
                for tail in parts(size-x,length-1,x):
                    yield (x,)+tail


def signs(p):
    return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])


@cache
def perms(n):
    return [(p,signs(p)) for p in permutations(range(n))]


def compositions(d,n):
    if n==1:
        yield (d,)
    else:
        for x in range(d+1):
            for rest in compositions(d-x,n-1):
                yield (x,)+rest


def ordinary(n,d):
    # Direct multisets of monomials and an ordinary Weyl alternant.
    w=[Counter() for _ in range(n+1)]
    w[0][(0,)*n]=1
    for v in compositions(d,n):
        for t in range(1,n+1):
            for u,num in w[t-1].items():
                w[t][tuple(x+y for x,y in zip(u,v))]+=num
    assert sum(w[n].values())==comb(comb(d+n-1,d)+n-1,n)
    for lam in parts(n*d,n):
        vec=lam+(0,)*(n-len(lam))
        f=sum(s*w[n][tuple(x-i+p[i] for i,x in enumerate(vec))] for p,s in perms(n))
        assert f>=0
        yield lam,f


@cache
def dim(rho,r):
    x=rho+(0,)*(r-len(rho))
    P=list((i,j) for j in range(r) for i in range(j))
    return prod(x[i]-x[j]+j-i for i,j in P)//prod(j-i for i,j in P)


def W(rho,r):
    values=[]
    for i,x in enumerate(rho):
        smaller=rho[i+1] if i+1<len(rho) else 0
        values.extend([min(i+1,r-i-1)]*(x-smaller))
    return sum(sorted(values,reverse=True)[:r])


def interlace(rho,r):
    x=rho+(0,)*(r-len(rho))
    for y in product(*(range(x[i+1],x[i]+1) for i in range(r-1))):
        yield tuple(i for i in y if i)


@cache
def cycledata(n):
    return [(c,factorial(n)//prod(i**m*factorial(m) for i,m in Counter(c).items()))
            for c in parts(n,n)]


def det(A):
    # Bareiss elimination with row swaps.
    n=len(A)
    if not n:
        return 1
    a=[row[:] for row in A]
    den=sgn=1
    for k in range(n-1):
        if not a[k][k]:
            pos=next((i for i in range(k+1,n) if a[i][k]),None)
            if pos is None:
                return 0
            a[k],a[pos]=a[pos],a[k]
            sgn*=-1
        for i in range(k+1,n):
            for j in range(k+1,n):
                num=a[i][j]*a[k][k]-a[i][k]*a[k][j]
                assert num%den==0
                a[i][j]=num//den
        den=a[k][k]
    return sgn*a[-1][-1]


@cache
def trace(cyc,rho):
    # Series for complete functions on the standard permutation subspace.
    deg=sum(rho)+len(rho)+1
    h=[1,-1]+[0]*deg
    for length in cyc:
        for i in range(length,len(h)):
            h[i]+=h[i-length]
    return det([[h[x-i+j] if x-i+j>=0 else 0 for j in range(len(rho))]
                for i,x in enumerate(rho)])


counts=Counter()


@cache
def invariant(n,rho):
    total=0
    r=n-1
    size=dim(rho,r)
    w=W(rho,r)
    for cyc,number in cycledata(n):
        c=trace(cyc,rho)
        s=n-cyc.count(1)
        if not s:
            assert c==size
        elif r>=2 and w:
            # (1-z/16)^16 <= exp(-z) on this range, all rational.
            z=Fraction(r*w,36*(r*r-1))*(r-Fraction((r-s)**2,r))
            assert 0<z<16
            assert abs(c)<=size*(1-z/16)**16
            counts["trace estimates"]+=1
        total+=c*number
    assert total%factorial(n)==0 and total>=0
    return total//factorial(n)


def caps():
    sample=None
    for n,dmax in [(3,10),(4,7),(5,5)]:
        r=n-1
        for d in range(1,dmax+1):
            for lam,f in ordinary(n,d):
                counts["ordinary labels"]+=1
                rho=lam[1:]
                inc=invariant(n,rho)
                loss=total=moment=high=0
                for eta in interlace(rho,r):
                    e=sum(rho)-sum(eta)
                    c=dim(eta,r-1)
                    total+=c
                    moment+=e*c
                    assert W(eta,r-1)>=W(rho,r)-2*r
                    counts["interlacing pairs"]+=1
                    if e>d:
                        counts["oversized branches"]+=1
                        high+=c
                        loss+=invariant(n-1,eta)
                assert total==dim(rho,r)
                assert r*moment==total*sum(rho)
                assert 0<=inc-f<=loss
                if high:
                    counts["cap active"]+=1
                    # Check the exact probability against a rational lower
                    # bound on the displayed exponential upper estimate.
                    m=Fraction(sum(rho),r)
                    v=1+Fraction(rho[0],r)
                    z=(d-m)**2/(16*d*v)
                    assert 0<=z<16
                    assert high<=total*(1-z/16)**16
                if inc>f:
                    counts["strict losses"]+=1
                if 0<inc-f<loss and len(rho)>1 and f>0 and sample is None:
                    sample=(n,d,lam,f,inc,loss,high,total)
    print("Finite tests",dict(sorted(counts.items())))
    print("Strict example n,d,lambda,F,I,upper loss,high dimension,total dimension",sample)


def H(n):
    value=0
    for c,z in cycledata(n):
        if all(i%2 for i in c):
            eps=prod(signs([(2*j)%l for j in range(l)]) for l in c)
            g=sum(gcd(x,y) for i,x in enumerate(c) for y in c[i+1:])
            value+=eps*z*2**(g-len(c)+1)
    assert value%factorial(n)==0
    return value//factorial(n)


def stairs():
    print("n H(n) verified by centered determinants")
    for n in range(3,19):
        rho=tuple(range(n-2,0,-1))
        twist=tuple(range(n-1,0,-1))
        h=H(n)
        for c,_ in cycledata(n):
            assert trace(c,rho)==trace(c,twist)
            if any(x%2==0 for x in c):
                assert trace(c,rho)==0
        assert factorial(n)*h==sum(z*trace(c,rho) for c,z in cycledata(n))
        print(n,h)
    assert 3*2**136>4*factorial(18)*H(17)
    assert 18**3*8 < 2**16


if __name__=="__main__":
    caps()
    stairs()
