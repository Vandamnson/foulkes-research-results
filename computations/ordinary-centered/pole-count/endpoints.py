"""Test signed and physical endpoints, pole and moment evaluations over a prime field."""
from itertools import combinations_with_replacement
from math import prod

assert __debug__
P = 1000000007
one = {(0,0,0):1}


def inv(v):
    return pow(v,-1,P)


def qprod(n):
    return prod((1-pow(q,j,P))%P for j in range(1,n+1))%P


def choose(n,k):
    if not 0<=k<=n:
        return 0
    return qprod(n)*inv(qprod(k)*qprod(n-k))%P


def monomials(X,i):
    for t in combinations_with_replacement(X,i):
        yield prod(t)%P


def factor(poly,degree,tag,slots,weight,kind):
    # degree refers to X. Only positive transverse sizes enter this routine.
    out={}
    for (p,y,z),v in poly.items():
        a=1
        for k in range((limit-p)//degree+1):
            key=(p+k*degree,y+k*tag,z+k*slots)
            out[key]=(out.get(key,0)+v*a)%P
            if kind=="subtract" and k==1:
                break
            a=a*weight%P
            if kind in ("series","alternating"):
                a=a*inv(1-pow(q,k+1,P))%P
            if kind=="alternating":
                a=-a*pow(q,k,P)%P
            if kind=="subtract":
                a=-a%P
    return {k:v for k,v in out.items() if v}


def cross(both):
    W=one
    for v in X:
        if both:
            W=factor(W,1,1,0,v,"subtract")
        W=factor(W,1,1,0,v*inv(q)%P,"subtract")
    return W


def signed(f,M,at_pole=False):
    W=cross(not at_pole)
    for i in range(1,limit+1):
        for v in monomials(X,i):
            if i<=M:
                start=int(i==1 and at_pole)
                W=factor(W,i,1,1,v*pow(q,start,P)%P,"series")
            W=factor(W,i,i,1,v*pow(q,f+1-i,P)%P,"alternating")
    return W


def physical(f,extras):
    W=cross(True)
    for i in range(1,limit+1):
        for v in monomials(X,i):
            for j in range(f+1-i):
                W=factor(W,i,0,1,v*pow(q,j,P)%P,"ordinary")
            if extras:
                for j in range(f+1-i,0):
                    W=factor(W,i,0,1,v*pow(q,j,P)%P,"subtract")
    return W


def collapse(W,weights,bytag):
    out={}
    for (p,y,z),v in W.items():
        k=(p,y if bytag else 0)
        out[k]=(out.get(k,0)+v*weights[z])%P
    return {k:v for k,v in out.items() if v}


def run(n,f):
    a=min(n,f)
    b=max(n,f)
    J=a-1
    pure=[choose(n+f-j,f) for j in range(limit+1)]
    direct=collapse(physical(f,False),pure,False)
    extended=collapse(physical(f,True),pure,False)
    exact=collapse(signed(f,limit),pure,False)
    assert extended==exact
    for p in range(f+2):
        assert direct.get((p,0),0)==extended.get((p,0),0)
    cut=signed(f,J)
    pole=[inv(qprod(f))]*(limit+1)
    # At z=1 the level-zero positive singleton cancels the first cross factor.
    lhs=collapse(cut,pole,True)
    rhs=collapse(signed(f,J,True),pole,True)
    assert lhs==rhs
    # True Gaussian rectangle versus the specialized moment, through the tag.
    U,V,x=[pow(q,e,P) for e in (a,b,f)]
    weights=[choose(a+b,a)]
    for j in range(J):
        t=pow(q,-j,P)
        w=weights[-1]*(1-U*t)*(1-V*t)*inv((1-U*V*t)*(1-x*t))%P
        weights.append(w)
        assert w==pure[j+1]
    small={k:v for k,v in cut.items() if k[1]<=J}
    actual=collapse(small,pure,True)
    assert actual==collapse(small,weights,True)
    assert all(z<=y<=p for p,y,z in cut)
    print(q,len(X),n,f,J,limit,len(actual),len(lhs),
          sum(direct.get((i,0),0)!=extended.get((i,0),0) for i in range(f+2,limit+1)))


if __name__=="__main__":
    print("q letters outer inner J pmax cut-entries pole-entries changed-degrees")
    for q,X,limit in [(2,(7,11),9),(101,(3,5,23),8),(523,(13,19),11)]:
        for a,b in [(3,4),(5,7),(6,7)]:
            run(a,b)
            run(b,a)
