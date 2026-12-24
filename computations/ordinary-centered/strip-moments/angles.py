"""Test the independent chord identity, truncation of total hits and positive frequencies."""
from collections import Counter
from math import prod, exp, sin, pi
from cmath import exp as cexp
from random import Random
assert __debug__


def series(q,theta,bit,L):
    if bit:
        return [1-q,q*cexp(1j*theta)]
    return [(1-q)*(q*cexp(1j*theta))**i for i in range(L+1)]


def collapse(P,T,L):
    v=[1]
    for i,(p,x) in enumerate(zip(P,T)):
        w=series(p,x,i%2,L)
        z=[0j]*(min(L+1,len(v)+len(w)-1))
        for j,a in enumerate(v):
            for k,b in enumerate(w[:len(z)-j]):
                z[k+j]+=a*b
        v=z
    return sum(v)


def check():
    cnt=Counter()
    rng=Random(748621)
    for n in (1,2,4,16,32,100):
        for h in range(24):
            P=[rng.uniform(.08,.35)/(1+j*.6) for j in range(n)]
            T=[rng.uniform(-pi,pi) for j in range(n)]
            if h%3==0:
                T=[0.]*(n-1)+[.025]
            def get(i,p,t):
                return (1-p+p*cexp(1j*t)) if i%2 else (1-p)/(1-p*cexp(1j*t))
            phi=prod(get(i,p,t) for i,(p,t) in enumerate(zip(P,T)))
            v=[4*sin(t/2)**2 for t in T]
            direct=prod((1-p*(1-p)*x) if i%2 else 1/(1+p*x/(1-p)**2)
                        for i,(p,x) in enumerate(zip(P,v)))
            assert abs(abs(phi)**2-direct)<2e-13
            energy=sum(p*t*t for p,t in zip(P,T))
            assert 2*(1-direct)>=.08*min(1,energy)
            cnt["independent sums"]+=1
            K=26
            z=collapse(P,T,K)
            a=collapse(P,[0.]*n,K).real
            restricted=2*(a*a-abs(z)**2)
            assert restricted>=.079*min(1,energy)
            assert abs(restricted-2*(1-direct))<.001*min(1,energy)
            cnt["relative truncations"]+=1
            cnt["one rare frequency"]+=h%3==0
            if n<5:
                # Direct finite pair average with total hit count restricted.
                from itertools import product
                L=4
                vals=[]
                for u in product(*(range(2 if i%2 else L+1) for i in range(n))):
                    if sum(u)>L:
                        continue
                    p=prod((P[i] if x else 1-P[i]) if i%2 else (1-P[i])*P[i]**x
                           for i,x in enumerate(u))
                    vals.append((p,sum(t*x for t,x in zip(T,u))))
                pair=sum(p*q*4*sin(.5*(u-v))**2 for p,u in vals for q,v in vals)
                cond=2*(collapse(P,[0.]*n,L).real**2-abs(collapse(P,T,L))**2)
                assert abs(cond-pair)<1e-12
                cnt["direct pair averages"]+=1
    for k,v in cnt.items():
        print(k,v)
        assert v


if __name__=="__main__":
    check()
