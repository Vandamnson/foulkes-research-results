"""Rational interval certificate for the remaining scalar estimate at m >= 32."""
from fractions import Fraction as Q
from itertools import permutations
from math import prod, factorial
assert __debug__

class Interval:
    def __init__(self,a,b=None):
        self.lo=Q(a)
        self.hi=Q(a if b is None else b)
        assert self.lo<=self.hi
    def __add__(a,b):
        b=box(b)
        return Interval(a.lo+b.lo,a.hi+b.hi)
    __radd__=__add__
    def __neg__(a):
        return Interval(-a.hi,-a.lo)
    def __sub__(a,b):
        return a+(-b)
    def __rsub__(a,b):
        return b+(-a)
    def __mul__(a,b):
        b=box(b)
        t=[i*j for i in (a.lo,a.hi) for j in (b.lo,b.hi)]
        return Interval(min(t),max(t))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=box(b)
        assert b.lo>0
        return a*Interval(1/b.hi,1/b.lo)
    def __rtruediv__(a,b):
        return box(b)/a
    def __pow__(a,n):
        assert n>=0
        return prod((a for _ in range(n)),start=Interval(1))
    def __repr__(a):
        return f"[{float(a.lo):.5g}, {float(a.hi):.5g}]"

def box(t):
    return t if isinstance(t,Interval) else Interval(t)

def fac(z,b,t,u):
    # ((bm+t)! / (bm+u)!) / m^(t-u)
    if t<u:return 1/fac(z,b,u,t)
    return prod((b+i*z for i in range(u+1,t+1)),start=Interval(1))

def choose(z,v,j):
    # binomial(m+v,j) / m^j
    if j<0:return Interval(0)
    return fac(z,1,v,v-j)/factorial(j)


def large(z,v,t):
    # h_{m-t}(1^{m+v}) / binomial(2m-1,m)
    return fac(z,2,v-t-1,-1)*fac(z,1,0,-t)*fac(z,1,-1,v-1)

def complete(z,v,t):
    # h_t(1^{m+v}) / m^t
    return choose(z,v+t-1,t)

def trace(z,i,eta,minus):
    # s_nu(1^{m+i}) or s_nu(1^{m+i-1},-1), divided by P0*m^(|eta|+i).
    j=sum(eta)
    ans=Interval(0)
    for u in range(i+1):
        ext=choose(z,i,i-u)
        if minus==3:
            ext=choose(z,i-3,i-u)
        elif minus:
            ext=z*choose(z,i-1,i-u-1)-choose(z,i-1,i-u)
        for pi in permutations(range(len(eta)+1)):
            sign=(-1)**(u+sum(a>b for v,a in enumerate(pi) for b in pi[v+1:]))
            t=j-pi[0]+u*(pi[0]==0)
            vals=[x-a+pi[a]-u*(pi[a]==0) for a,x in enumerate(eta,1)]
            if any(x<0 for x in vals):continue
            assert sum(vals)==t-u
            assert 0<=j+2*u-t
            if minus==3:
                terms=[large(z,i-3,t+3*w) for w in range(4)]
                h=sum(terms[:3])+Interval(0,Q(3,2)*terms[3].hi)
                for x in vals:
                    h*=sum(z**(3*w)*complete(z,i-3,x-3*w) for w in range(x//3+1))
            elif minus:
                terms=[large(z,i-1,t+w) for w in range(11)]
                h=sum((-1)**w*terms[w] for w in range(10))+Interval(0,terms[10].hi)
                for x in vals:
                    h*=sum((-z)**w*complete(z,i-1,x-w) for w in range(x+1))
            else:
                h=large(z,i,t)*prod(complete(z,i,x) for x in vals)
            ans+=sign*z**(j+2*u-t)*ext*h
    return ans


def margin(d,eta,z):
    D=[trace(z,i,eta,False) for i in range(d+1)]
    A=[trace(z,i,eta,True) for i in range(d+1)]
    # s/m, normalizing degree Q=binomial(2m-1,m)*m^(d+|eta|).
    v=1+(d+2)*z
    def moment(index,values,offset=0,absolute=False):
        return z**offset*sum(
            (1 if absolute else (-1)**(d-i-offset))*choose(z,d+2-index,d-i-offset)*values[i]
            for i in range(d+1-offset))
    def total(index,offset=0):
        return moment(index,D,offset,True)
    R=moment(0,D)
    C=moment(1,[D[i]*(2/(1+i*z)-1) for i in range(d+1)])+moment(1,D,1)
    A2=moment(2,A)-moment(2,D,2)
    small=Q(1,100)
    zT=(v-z)*(R+A2-small)/2-z*(C+small)
    upperB=7*total(1)+small
    upperC2=total(2)+total(2,2)+small
    upperA3=moment(3,[trace(z,i,eta,3) for i in range(d+1)])+small
    upperD=6*total(0)+D[0]
    ans=(9*v*v+3*v*z)*zT-24*v*v*z*R-3*v*z*z*upperB-3*v*(v-z)*z*upperC2
    ans-=4*choose(z,d+2,3)*(upperA3-R)+6*z**3*upperD
    ans-=z*Q(1,1000)*(60*v*v+30)
    return ans


if __name__=="__main__":
    z=32
    assert Q(4096*z**6*2*(2*z+1),4**z)<Q(1,100)
    assert 32*z**3*Q(3,5)**(z-3)<1
    assert 240*z**3*(2*z+1)*Q(3,8)**z<Q(1,1000)
    for d,eta in [(1,()),(1,(1,)),(1,(2,)),(1,(1,1)),(2,())]:
        bounds=[margin(d,eta,Interval(Q(i,32*64),Q(i+1,32*64))).lo for i in range(64)]
        print(d,eta,"cells",len(bounds),"lower bound in thousandths",int(min(bounds)*1000))
        assert min(bounds)>Q(1,10)
