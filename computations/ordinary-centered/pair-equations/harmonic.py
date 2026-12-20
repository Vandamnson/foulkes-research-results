"""Two constructions of the pair operator and exact local identities."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"exterior-transfer"))
from reverse import powers, add, sub, cuts, factor, inverse

assert __debug__


def sparse(D):
    return {k:v for k,v in D.items() if v}


def plus(*terms):
    out=Counter()
    for mult,D in terms:
        for k,v in D.items():
            out[k]+=mult*v
    return sparse(out)


def apply(D,fun):
    out=Counter()
    for k,c in D.items():
        for j,w in fun(*k).items():
            out[j]+=c*w
    return sparse(out)


@cache
def harmonic(t):
    return sum((F(1,k) for k in range(1,t+1)),F(0))


@cache
def divided(u,v,k):
    # Transfer k from v to u and then k back, dividing by (k!)^2.
    out=Counter()
    for m,q,x in cuts(v)[k]:
        for n,p,y in cuts(add(u,m))[k]:
            out[p,add(q,n)]+=x*y
    return sparse(out)


@cache
def energy(u,v):
    # Newton expansion, using direct divided powers of the transfers.
    return plus(*((F((-1)**(k-1),2*k),divided(u,v,k))
                  for k in range(1,sum(u)+1)))


@cache
def projectors(u,v):
    # Separate construction by spectral interpolation of R P.
    d=sum(u)
    out=[]
    for t in range(d+1):
        col={(u,v):1}
        for j in range(d+1):
            if j!=t:
                den=t*(t+1)-j*(j+1)
                K=apply(col,lambda p,q:divided(p,q,1))
                col=plus((F(1,den),K),(F(-j*(j+1),den),col))
        out.append(col)
    assert plus(*((1,E) for E in out))=={(u,v):1}
    return tuple(reversed(out))  # index by the second row


def grad(u,v):
    out={}
    for e in powers(len(u),1):
        if (c:=u[e.index(1)]):
            out[e,sub(u,e),v]=c
    return out


def P(mark,u,v):
    return plus((F(1,sum(u)+1),grad(add(mark,u),v)))


def H(mark,u,v):
    return {(mark,p,q):c for (p,q),c in energy(u,v).items()}


def local(c,h):
    d=c-1
    count=0
    for u,v in product(powers(h,d),repeat=2):
        E=projectors(u,v)
        assert energy(u,v)==plus(*((harmonic(d-r),D) for r,D in enumerate(E)))
    for u,v in product(powers(h,c),powers(h,d)):
        # Compare the inverse from the previous note to the off-diagonal
        # block of H. The vector x is the full gradient, not divided by c.
        x=grad(u,v)
        assert apply(x,P)==x
        hx=apply(x,H)
        lhs=plus((2,hx),(-2,apply(hx,P)))
        col=apply(inverse(u,v),grad)
        sw={(e,q,p):F(t,factor(c)) for (e,p,q),t in col.items()}
        assert apply(sw,P)==plus((F(1,c),x))
        assert lhs==plus((F(1,c),x),(-1,sw))
        count+=1
    print("c h",c,h,"energy columns",len(powers(h,d))**2,
          "off-diagonal identities",count)


if __name__=="__main__":
    for c in range(2,10):
        local(c,2)
    for c in [3,4,5]:
        local(c,3)
