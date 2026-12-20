"""Verify the single projection equation on full balanced weights."""
from collections import Counter
from itertools import combinations
import numpy as np
from signature import powers, weight, add, sub, insert, factor, inverse
from reverse import rank


def alternating(u,T):
    for j,v in enumerate(T):
        yield (u,v,T[:j]+T[j+1:]),(-1)**j


def check(a,h):
    B=powers(h,a-1)
    w=tuple((a*a+h-1-i)//h for i in range(h))
    small=[]
    large=[]
    for T in combinations(B,a):
        u=sub(w,weight(T))
        if min(u)>=0:
            small.append((u,T))
    for S in combinations(B,a-1):
        for v in B:
            u=sub(sub(w,weight(S)),v)
            if min(u)>=0:
                large.append((u,v,S))
    m,n=len(small),len(large)
    rows={z:i for i,z in enumerate(large)}
    idx={z:i for i,z in enumerate(small)}
    A=np.zeros((n,n),np.int64)
    B0=np.zeros((n,m),np.int64)
    C0=np.zeros((m,n),np.int64)
    R=np.zeros((n,m),np.int64)
    L=np.zeros((m,m),np.int64)
    for j,(u,v,S) in enumerate(large):
        # R_1 followed by the swap. A is constructed without an inverse.
        for e in powers(h,1):
            c=u[e.index(1)]
            if c:
                A[rows[add(v,e),sub(u,e),S],j]+=c
        s,T=insert(v,S)
        if s:
            C0[idx[u,T],j]=s
    for j,(u,T) in enumerate(small):
        L[j,j]+=factor(a)
        for z,c in alternating(u,T):
            B0[rows[z],j]=c
            _,v,S=z
            for (p,q),b in inverse(u,v).items():
                R[rows[p,q,S],j]+=b*c
                s,N=insert(q,S)
                if s:
                    L[idx[p,N],j]+=s*b*c
    assert np.array_equal(C0@B0,a*np.eye(m,dtype=np.int64))
    assert np.array_equal(A@R,factor(a)*B0)
    matrix=A+B0@C0  # B0 C0 = aP on the distinguished-slot space
    assert np.array_equal(matrix@R,B0@L)
    k=m-rank(L)
    assert n-rank(matrix)==k
    print("a h",a,h,"weight",w,"dimensions",m,n,"common nullity",k)


if __name__=="__main__":
    for params in [(3,3),(4,3)]:
        check(*params)
