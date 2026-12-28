"""Finite comparisons for the final layer using Gaussian multiplication."""
from math import comb
from rays import START,height
import sys
sys.path.insert(0,"../common-roots")
from odd import diff,hw
assert __debug__

def update(p,a,b):
    # Multiply normalized q-polynomial by (1-q^a)/(1-q^b).
    d=len(p)-1+a-b
    n=d//2+1
    x=p[:n]
    if len(x)<n:x+=[0]*(n-len(x))
    if a<n:
        for i in range(a,n):x[i]-=p[i-a]
    for i in range(b,n):x[i]+=x[i-b]
    return x+x[d-n::-1] if d>=n else x

def gaussian(n,p):
    x=[1]
    for i in range(1,min(n,p)+1):x=update(x,n+p+1-i,i)
    assert sum(x)==comb(n+p,p)
    return x

def at(x,j):
    return x[j] if 0<=j<len(x) else 0

def second(P,h):
    j=(len(P)+1-h)//2
    return 2*at(P,j-1)-at(P,j)-at(P,j-2)

def brackets(x,h,a,b):
    j=(len(x)+a+b-1-h)//2
    return at(x,j-a)+at(x,j-b)-at(x,j)-at(x,j-a-b)

def products(n,D,tmax):
    A=gaussian(n,D)
    B=gaussian(n,D-1)
    C=gaussian(n,D-2)
    for k in (1,2):A=update(A,n-2+k,k)
    for t in range(1,tmax+1):
        A=update(A,n+t,t+2)
        A=update(A,n+D+t,D+t)
        assert len(A)-1==(n-2)*(t+2)+n*(D+t)
        assert sum(A)==comb(n+t,t+2)*comb(n+D+t,n)
        yield t,A,B,C

def central(n,D,t,A,B,C,h):
    assert (n-h)%2==0
    return second(A,h)-brackets(B,h,n+t,t+2)+brackets(C,h,t+3,t+1)

def first(n,D,A,B,C):
    # Check all scalar outputs for the first layer when t=1 and n is even.
    vals=[central(n,D,1,A,B,C,0)//2]
    for k in range(2,min((D*D-1)//4,len(A)-1)+1,2):
        vals.append(vals[-1]+central(n,D,1,A,B,C,k))
    count=0
    for X in range(1,D//2+1):
        if D>=45 and X!=D//2:continue
        v=hw(diff(X,D-X,1))
        value=sum(x*at(vals,j//2) for j,x in v.items())
        assert value>=0,(n,D,X,value)
        count+=1
    return count

def finite():
    dchecks=scalar=triples=0
    for D in range(3,107,2):
        n=5
        while True:
            full=(n+D-1<111) if D>9 else n<START
            extra=D<=43 and n>=9 and n*(D+1)*(n+D+2)<16*height(1,D)**2
            if not full and not extra:break
            tmax=D//2 if full else 1
            for t,A,B,C in products(n,D,tmax):
                triples+=1
                for h in range(2+n%2,2*t+5,2):
                    b=central(n,D,t,A,B,C,h)
                    assert b>=0,(n,D,t,h,b)
                    dchecks+=1
                if t==1 and n%2==0:scalar+=first(n,D,A,B,C)
            n+=1
    print("triples",triples,"central differences",dchecks,"scalar outputs",scalar)

def external():
    # Additional checks at small D for the exterior factor.
    from cluster import mul,G
    count=0
    for D in range(5,44,2):
        for X in range(2,D//2+1):
            for t in range(1,X):
                T=diff(X,D-X,t)
                d=len(T)-1
                assert min(T)>=0 and min(hw(mul(T,G(1,1))).values(),default=0)>=0
                for e in range(1,d):
                    for j in range(e+1,(d+e)//2+1):
                        if T[j]<T[j-e-1]:
                            if t>=2:assert e<=2*t+2
                            if e>=4:assert d+e==2*j
                    count+=1
    print("exterior multipliers",count)
    for h in range(23,55):
        f=gaussian(h-1,h+1)
        i=(len(f)-1)//2
        assert f[i]-f[i-1]>100*h*h
    print("central Gaussian comparison for 23 through 54")

if __name__=="__main__":
    external()
    finite()
