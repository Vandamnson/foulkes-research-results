"""Exact trace calculation by deleting one label, and an independent product check."""
from collections import Counter
from functools import cache
from itertools import permutations
from math import prod, factorial, comb
from fractions import Fraction as Q

assert __debug__


@cache
def vectors(n,k):
    if k==0: return ((),) if n==0 else ()
    return tuple((i,)+a for i in range(n+1) for a in vectors(n-i,k-1))


@cache
def shapes(n):
    if not n: return ((),)
    return tuple((i,)+v for i in range(1,n+1) for v in shapes(n-i)
                 if not v or v[0]<=i)


def den(rho):
    return prod(j**i*factorial(i) for j,i in Counter(rho).items())


def cat(rho,nu):
    return tuple(sorted(rho+nu,reverse=True))


def sign(v):
    return (-1)**sum(a<b for i,a in enumerate(v) for b in v[i+1:])


@cache
def char(lam,rho):
    # Multiply the alternant by a single power sum at each step.
    if not rho: return int(not lam)
    assert sum(lam)==sum(rho)
    top=[v+len(lam)-1-i for i,v in enumerate(lam)]
    total=0
    for j in range(len(top)):
        w=top.copy()
        w[j]-=rho[0]
        if min(w)<0 or len(set(w))!=len(w): continue
        shp=tuple(c for i,v in enumerate(sorted(w,reverse=True))
                  if (c:=v-len(w)+1+i))
        total+=sign(w)*char(shp,rho[1:])
    return total


def model(F,eps,X,z):
    @cache
    def E(k,l):
        if k<0: return 0
        if all(x==1 for x in X): return comb(k+len(X),k)
        return sum(prod(x**(a*l) for x,a in zip(X,v))
                   for i in range(k+1) for v in vectors(i,len(X)))
    A=z*E(F-1,1)
    B=z*E(F+1,1)

    @cache
    def activity(r,s):
        assert r+s
        vals=Counter()
        for l in range(1,r+s+1):
            if r%l or s%l: continue
            i,j=r//l,s//l
            if r+s>1:
                base=Q(eps**(l-1)*z**l*E(F-i+j,l),l)
                for rho in shapes(i):
                    for nu in shapes(j):
                        key=(tuple(l*a for a in rho),tuple(l*b for b in nu))
                        vals[key]+=base/(den(rho)*den(nu))
            if (i,j)==(1,0): vals[(l,),()]-=(1+sum(Q(1,x)**l for x in X))/l
            if (i,j)==(0,1): vals[(),(l,)]-=Q(1+sum(x**l for x in X),l)
            if (i,j)==(1,1): vals[(l,),(l,)]-=Q(1,l)
        scale=Q(factorial(r)*factorial(s),A**r*B**s)
        return {k:w*scale for k,w in vals.items() if w}

    @cache
    def distribution(p,v):
        if p+v==0: return {((),()):Q(1)}
        red=int(p>0)
        blue=1-red
        out=Counter()
        for r in range(red,p+1):
            for s in range(blue,v+1):
                # Label 1 is either unused or in a chosen subset.
                terms=Counter(activity(r,s))
                if r+s==1: terms[(1,)*r,(1,)*s]+=1
                mult=comb(p-red,r-red)*comb(v-blue,s-blue)
                for (a,b),w in terms.items():
                    for (c,d),t in distribution(p-r,v-s).items():
                        out[cat(a,c),cat(b,d)]+=w*t*mult
        return out

    @cache
    def trace(sigma,xi):
        return sum(w*char(sigma,a)*char(xi,b)
                   for (a,b),w in distribution(sum(sigma),sum(xi)).items())

    return A,B,activity,trace


def direct(p,v,F,eps,X,z):
    # No logarithms, power sums, or subset counts here.
    # Scale each Z by prod(X) to make every coefficient integral.
    l,k=min(p,3),min(v,3)
    R=prod(X)
    poly={(0,)*(l+k):1}

    def factor(alpha,w,repeat=False):
        r,s=sum(alpha[:l]),sum(alpha[l:])
        for a,val in list(poly.items()):
            b=a
            i,j=sum(a[:l]),sum(a[l:])
            while i+r<=p and j+s<=v:
                b=tuple(x+y for x,y in zip(b,alpha))
                val*=w
                poly[b]=poly.get(b,0)+val
                if not repeat: break
                i,j=i+r,j+s

    for i in range(p+1):
        for j in range(v+1):
            if i+j==0: continue
            for u in vectors(i,l):
                for t in vectors(j,k):
                    if (i,j)==(1,0):
                        for x in (1,)+X: factor(u+t,-(R//x))
                    if (i,j)==(0,1):
                        for x in (1,)+X: factor(u+t,-x)
                    if (i,j)==(1,1): factor(u+t,-R)
                    for m in range(F-i+j+1):
                        for alpha in vectors(m,len(X)):
                            h=z*R**i*prod(x**r for x,r in zip(X,alpha))
                            factor(u+t,h,eps==1)

    def shifts(lam,n):
        for w in permutations(range(n)):
            ex=tuple(h-i+w[i] for i,h in enumerate(lam+(0,)*(n-len(lam))))
            if min(ex,default=0)>=0:
                yield ex,(-1)**(n*(n-1)//2)*sign(w)

    def extract(sigma,xi):
        return Q(sum(s*t*poly.get(a+b,0)
                     for a,s in shifts(sigma,l) for b,t in shifts(xi,k)),R**p)

    return extract


def run():
    for eps in (-1,1):
        tested=negative=mixed=0
        for F,X,z in [(1,(2,3),2),(3,(2,2),3)]:
            A,B,_,trace=model(F,eps,X,z)
            for n in range(6):
                for p in range(n+1):
                    v=n-p
                    coeff=direct(p,v,F,eps,X,z)
                    for sigma in shapes(p):
                        for xi in shapes(v):
                            if max(len(sigma),len(xi))>3: continue
                            ref=coeff(sigma,xi)
                            value=trace(sigma,xi)*A**p*B**v/(factorial(p)*factorial(v))
                            assert value==ref,(F,eps,sigma,xi,value,ref)
                            tested+=1
                            negative+=int(ref<0)
                            mixed+=int(min(p,v)>0)
        print('sign',eps,'exact product comparisons',tested,'mixed',mixed,'negative',negative)


if __name__=='__main__':
    run()

