"""Exact tests of conditional cumulants, tilting and the rank-change formulas."""
from fractions import Fraction as Q
from functools import cache
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'balanced-flags'))
from check import branch,dim,info,pts
assert __debug__


@cache
def cums(x):
    n=len(x)
    d,L,R,v=info(x)
    a=[z-d+Q(n-1-2*i,2) for i,z in enumerate(x)]
    p2=sum(t**2 for t in a)
    p3=sum(t**3 for t in a)
    p4=sum(t**4 for t in a)
    p20=Q(n*(n*n-1),12)
    p40=Q(n*(n*n-1)*(3*n*n-7),240)
    assert p2-p20==L+R
    den=prod(range(n,n+4))
    return v,2*p3/prod(range(n,n+3)),6*(p4-p40)/den+3*(p2*p2-p20*p20)*(
        Q(1,den)-Q(1,n*n*(n+1)*(n+1)))


@cache
def moment(x):
    return sum(Q(dim(y),dim(x))*Q(3,2)**(sum(x)-sum(y)) for y in branch(x))


def test(x):
    n=len(x)
    m=n-1
    d=Q(sum(x),n)
    v,c3,c4=cums(x)
    a=Q(m,n)*v
    b=c4+3*a*a
    S=Q()
    M=[Q()]*5
    T=[Q()]*3
    second=tilted=Q()
    drift=Q()
    weights=()
    for y in branch(x):
        p=Q(dim(y),dim(x))
        s=sum(x)-sum(y)
        u=s-d
        vy,c3y,c4y=cums(y)
        sy=Q(m-1,m)*vy
        my=moment(y)
        S+=p*my
        for j in range(5):
            M[j]+=p*u**j
        T[0]+=p*vy
        T[1]+=p*c3y
        T[2]+=p*(c4y+3*sy*sy)
        second+=p*u*u*(sy+u*u/m**2)
        # Check the actual tilted joint law in either branching order.
        tilted+=p*my*Q(5,4)**s
        drift+=p*Q(3,2)**s*u
        weights+=((p,s),)
    assert M==[1,0,a,c3,b]
    assert S==moment(x)
    assert T[0]==v
    assert T[1]==(1-Q(3,m*m)-Q(2,m**3))*c3
    assert T[2]==(1-Q(4,m*m)-Q(3,m**4))*b+6*second/m**2
    reverse=sum(Q(dim(z),dim(x))*Q(3,2)**(sum(x)-sum(y))*
                Q(5,4)**(sum(y)-sum(z)) for y in branch(x) for z in branch(y))
    assert reverse==tilted
    assert drift>=0
    assert ((n+1)**2-1)*cums(x+(0,))[0]-(n*n-1)*v==sum(x)+Q(sum(x)**2,n*(n+1))
    return len(weights)


if __name__=='__main__':
    rows=edges=0
    for n in range(3,8):
        for N in range(14):
            for x in pts(N,N,n):
                edges+=test(x)
                rows+=1
    print('Conditional cumulants, tilt exchange and padding:',rows,'rows,',edges,'steps')

