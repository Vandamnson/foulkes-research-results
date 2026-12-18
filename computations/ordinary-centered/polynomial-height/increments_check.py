"""Compare both conditional increments with independent full Weyl coefficients."""
from functools import cache
from itertools import product
from pathlib import Path
import sys
base=Path(__file__).resolve().parent.parent
sys.path[:0]=[str(base/'binary-asymptotics'),str(base/'singleton-count')]
from coefficients import weyl_table
from increments import shifts
assert __debug__


@cache
def G(f,l,k):
    if min(f,l,k)<0 or k>f*l:return 0
    if not k:return 1
    return G(f-1,l,k)+G(f,l-1,k-f)


@cache
def first(f,l,k):
    # The right hand side of Conditional (4).
    return sum(G(f,l,k-i)-G(f,l,k-i-f) for i in range(l+1,k+1,l+1))


@cache
def H(f,j,k,v):
    if j<0 or k<0 or sum(v)<j or sum(v)+k>f*j:return 0
    if j==0:return int(k==0 and not any(v))
    value=0
    for s in range(1,j+1):
        for y in product(*(range(i//s+1) for i in v)):
            if not 1<=sum(y)<=f:continue
            w=tuple(i-s*g for i,g in zip(v,y))
            for h in range(min(k//s,f-sum(y))+1):
                value+=H(f,j-s,k-s*h,w)
    assert value%j==0
    return value//j


@cache
def layer(degree,j,v):
    # For each of j degree-exact sites, the axis power is fixed by the
    # other exponents and may be zero. This includes the pure mode.
    if sum(v)>degree*j:return 0
    if not j:return int(not any(v))
    value=0
    for s in range(1,j+1):
        for y in product(*(range(i//s+1) for i in v)):
            if sum(y)>degree:continue
            w=tuple(i-s*g for i,g in zip(v,y))
            value+=layer(degree,j-s,w)
    assert value%j==0
    return value//j


@cache
def degree_change(f,j,k,v):
    value=0
    for s in range(1,min(j,(k+sum(v))//(f+1))+1):
        for y in product(*(range(i+1) for i in v)):
            rem=k-s*(f+1)+sum(y)
            if rem<0:continue
            w=tuple(i-g for i,g in zip(v,y))
            value+=layer(f+1,s,y)*H(f,j-s,rem,w)
    return value


def conditional(n,f,m,nu):
    M=[0]*(n+1)
    site=[0]*(n+2)
    cap=[0]*(n+1)
    for shifted,sign in shifts((m,)+nu,True):
        r,v=shifted[0],shifted[1:]
        for j in range(n+1):
            for k in range(r+1):
                g=G(f,n-j,r-k)
                h=H(f,j,k,v)
                M[j]+=sign*g*h
                site[j]+=sign*first(f,n-j,r-k)*h
                cap[j]+=sign*g*degree_change(f,j,k,v)
        site[n+1]+=sign*H(f,n+1,r,v)
    return (sum(M),sum(site),sum(cap)),sum(x<0 for a in (M,site,cap) for x in a)


def direct(n,f,m,nu):
    (_,table),=weyl_table(n,f,[nu])
    i=sum(nu)+m
    return table[i]-table[i-1]


def run():
    modes=0
    for f in range(1,14):
        for l in range(16):
            for k in range(f*(l+1)+2):
                assert first(f,l,k)==G(f,l+1,k)-G(f,l,k)
                modes+=1
    print('Exact pure Gaussian recurrence tests',modes)
    cnt=neg=0
    for a,m,nu,gap in [(7,12,(2,),3),(8,15,(4,1),2),(9,15,(2,2),3),
                        (9,17,(3,1,1),2),(12,22,(4,3),2),(15,32,(5,),2),
                        (16,39,(5,1),2),(12,29,(1,1),2)]:
        steps=[]
        initial=direct(a,a,m,nu)
        for j in range(a,a+gap):
            pair=[]
            for n,f in dict.fromkeys([(j,a),(a,j)]):
                (value,site,cap),bad=conditional(n,f,m,nu)
                assert value==direct(n,f,m,nu)
                assert site==direct(n+1,f,m,nu)-value
                assert cap==direct(n,f+1,m,nu)-value
                assert min(site,cap)>=0
                if f==a:pair.append(site)
                if n==a:pair.append(cap)
                cnt+=1
                neg+=bad
            assert len(pair)==2
            steps.append(tuple(pair))
        T=direct(a+gap,a,m,nu)
        S=direct(a,a+gap,m,nu)
        assert T==initial+sum(x for x,y in steps)
        assert S==initial+sum(y for x,y in steps)
        assert T>=S
        print('a',a,'m',m,'nu',nu,'base',initial,'steps',steps,'T-S',T-S)
    print('Endpoint triples',cnt,'negative individual summands by count',neg)


if __name__=='__main__':run()

