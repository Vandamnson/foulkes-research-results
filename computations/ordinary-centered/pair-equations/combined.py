"""Compare the harmonic commutator to the transfer and gradient separately."""
from harmonic import *
from itertools import combinations
from reverse import weight, insert, rank, reverse
from gradient import column
import numpy as np


@cache
def local_bracket(e,u,v):
    t={(e,u,v):1,(e,v,u):-1}
    return plus((1,apply(apply(t,H),P)),(-1,apply(apply(t,P),H)))


def commutator(e,T):
    # Realize exterior powers by alternating determinants. Sum on each
    # unordered pair, then alternate the remaining distinguished low slot.
    a=len(T)-1
    out=Counter()
    for i,j in combinations(range(a+1),2):
        R=T[:i]+T[i+1:j]+T[j+1:]
        for (x,p,q),c in local_bracket(e,T[i],T[j]).items():
            s,U=insert(q,R)
            if s:
                out[x,p,U]+=s*(-1)**(i+j-1)*c*2*a*factor(a)
    return sparse(out)


def old(e,T):
    # Earlier integer formula for L j, and the gradient obstruction on j.
    L=reverse(e,T)
    derivative=Counter()
    for (u,R),c in L.items():
        for x in powers(len(u),1):
            if (w:=u[x.index(1)]):
                derivative[x,sub(u,x),R]+=c*w
    gradient=Counter()
    for i,t in enumerate(T):
        for z,c in column(add(e,t),T[:i]+T[i+1:],"alternating").items():
            gradient[z]+=(-1)**i*c
    return L,plus((1,derivative),(-1,gradient))


def exact_rank(cols):
    idx={z:i for i,z in enumerate(set().union(*(set(v) for v in cols)))}
    A=np.zeros((len(idx),len(cols)),dtype=np.int64)
    for j,w in enumerate(cols):
        for z,c in w.items():
            assert int(c)==c
            A[idx[z],j]=int(c)
    return rank(A)


def test(a,h):
    low=powers(h,a-1)
    target=tuple((a*a+h-1-i)//h for i in range(h))
    L=[]
    B=[]
    for T in combinations(low,a+1):
        e=sub(target,weight(T))
        if min(e)<0:
            continue
        y,b=old(e,T)
        assert b==commutator(e,T)
        L.append(y)
        B.append(b)
    k=exact_rank(B)
    assert k==len(B)
    print("a h",a,h,"weight",target,"columns",len(L),
          "reverse rank",exact_rank(L),"commutator rank",k)


if __name__=="__main__":
    e=(1,0,0)
    T=tuple(sorted(((2,0,0),(1,1,0),(0,2,0),(1,0,1))))
    y,b=old(e,T)
    assert not y and b==commutator(e,T) and b
    print("Earlier kernel example has",len(b),"nonzero commutator entries.")
    for a in [3,4,5]:
        test(a,3)
