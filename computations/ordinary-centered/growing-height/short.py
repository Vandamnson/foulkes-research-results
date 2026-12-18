"""Exact test for the short-alphabet normalization by two different expansions."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial, prod
from collections import defaultdict
assert __debug__


def tuples(bounds):
    return product(*(range(b+1) for b in bounds))


def det_terms(s):
    for perm in permutations(range(s)):
        yield perm, (-1)**sum(i<j and perm[i]<perm[j]
                               for i in range(s) for j in range(s))


def monomial(x, a):
    return prod(u**i for u,i in zip(x,a))


def mul(F,G,lim):
    out=defaultdict(Q)
    for a,v in F.items():
        for b,w in G.items():
            c=tuple(i+j for i,j in zip(a,b))
            if all(i<=j for i,j in zip(c,lim)):
                out[c]+=v*w
    return {a:v for a,v in out.items() if v}


def delta_R(x,beta,B):
    s=len(beta)
    zero=(0,)*s
    out=dict(det_terms(s))
    for i in range(s):
        e=tuple(int(i==j) for j in range(s))
        for u in (1,)+x:
            out=mul(out,{zero:1,e:-1/(B*u)},beta)
    return out


def direct(x,z,a,beta):
    # Divide the capped product by its value with short letters set to zero.
    out=delta_R(x,beta,Q(1))
    for u in tuples(beta):
        if not 1<=sum(u)<=a:
            continue
        top=min(j//i for j,i in zip(beta,u) if i)
        for b in tuples([a-sum(u)]*len(x)):
            if 2<=sum(u)+sum(b)<=a:
                f=z*monomial(x,b)
                out=mul(out,{tuple(l*i for i in u):f**l for l in range(top+1)}, beta)
    return out.get(beta,Q(0))


def functional(x,z,a,beta):
    s=len(beta)
    zero=(0,)*s
    p=sum(beta)-s*(s-1)//2
    B=z*(prod(1/(1-u) for u in x)-1)
    # Use the uncapped linear coefficient, retaining the finite correction.
    lg=defaultdict(Q)
    for u in tuples(beta):
        if not 1<=sum(u)<=min(a,p):
            continue
        for l in range(1,p//sum(u)+1):
            v=tuple(i*l for i in u)
            f=sum(monomial(x,tuple(i*l for i in b))
                  for b in tuples([a]*len(x)) if 2<=sum(u)+sum(b)<=a)
            lg[v]+=f*z**l/(l*B**sum(v))
        if sum(u)==1:
            lg[u]-=1
    # Euler derivative recurrence for exp(lg).
    G={zero:Q(1)}
    for u in sorted(tuples(beta),key=sum):
        if 0<sum(u)<=p:
            G[u]=sum(sum(b)*v*G.get(tuple(i-j for i,j in zip(u,b)),Q(0))
                     for b,v in lg.items())/Q(sum(u))
    poly=mul(delta_R(x,beta,B),G,beta)
    return B**p * sum(v/prod(factorial(i-j) for i,j in zip(beta,u))
                      for u,v in poly.items())


def leading(beta,B):
    # Pure linear model at r_j=beta_j/B. The normalization with the
    # positive power of the radius loses only the Vandermonde scale.
    s=len(beta)
    h=s*(s-1)//2
    p=sum(beta)-h
    r=tuple(Q(j,B) for j in beta)
    delta=prod(i-j for k,i in enumerate(beta) for j in beta[k+1:])
    c=sum(sign*Q(B**p,prod(factorial(i-j) for i,j in zip(beta,u)))
          for u,sign in det_terms(s) if all(j<=i for i,j in zip(beta,u)))
    assert c==Q(B**p*delta,prod(factorial(i) for i in beta))
    assert c*monomial(r,beta)*B**h==delta*prod(Q(i**i,factorial(i)) for i in beta)
    return c*monomial(r,beta)*B**h, c/monomial(r,beta)*B**h


if __name__=='__main__':
    count=model=nonzero=0
    for beta in [(1,),(3,),(2,1),(3,2),(4,1),(5,3),
                 (3,2,1),(4,3,1),(4,3,2),(5,3,2,1)]:
        t,u=leading(beta,10**3)
        v,w=leading(beta,10**9)
        assert t==v and w==u*10**(12*sum(beta))
        model+=1
        for a in [3,5]:
            for x in [(Q(1,2),),(Q(2,3),Q(1,4)),(Q(3,5),Q(3,5))]:
                for z in (Q(1,3),Q(7,8)):
                    c=direct(x,z,a,beta)
                    assert c==functional(x,z,a,beta),(a,x,z,beta)
                    count+=1
                    nonzero+=int(c!=0)
    print('Exact short coefficient tests',count,'nonzero',nonzero)
    print('Pure linear tests of the sign of the normalizing exponent',model)

