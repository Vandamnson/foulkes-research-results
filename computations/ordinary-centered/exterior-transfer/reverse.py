"""Integer checks of the reverse transfer. Wedges use alternating determinants."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb, factorial, isqrt, lcm, prod
import numpy as np

assert __debug__


@cache
def powers(h, d):
    if h == 1:
        return ((d,),)
    return tuple((i,)+p for i in range(d+1) for p in powers(h-1,d-i))


def add(u,v):
    return tuple(x+y for x,y in zip(u,v))


def sub(u,v):
    return tuple(x-y for x,y in zip(u,v))


def weight(M):
    return tuple(map(sum,zip(*M)))


def insert(t,L):
    if t in L:
        return 0,None
    return (-1)**sum(v<t for v in L),tuple(sorted((t,)+L))


def sign(L):
    return (-1)**sum(x>y for i,x in enumerate(L) for y in L[i+1:])


@cache
def cuts(u):
    # Choose k of the labeled copies of the letters in u.
    out=defaultdict(list)
    for v in product(*(range(t+1) for t in u)):
        out[sum(v)].append((v,sub(u,v),prod(comb(x,y) for x,y in zip(u,v))))
    return out


@cache
def factor(a):
    return lcm(*(a*comb(a-1,r) for r in range(a)))


@cache
def inverse(u,v):
    # Formula (9) multiplied by factor(a), verified by applying A directly.
    a=sum(u)
    assert sum(v)==a-1
    result=Counter()
    for r in range(a):
        c=(-1)**(a-r-1)*factor(a)//(a*comb(a-1,r))
        for x,y,s in cuts(u)[r]:
            for p,q,t in cuts(v)[r]:
                result[add(y,p),add(q,x)]+=c*s*t
    check=Counter()
    for (p,q),c in result.items():
        for i,e in enumerate(powers(len(u),1)):
            j=e.index(1)
            if p[j]:
                check[add(q,e),sub(p,e)]+=p[j]*c
    assert check==Counter({(u,v):factor(a)})
    return {z:c for z,c in result.items() if c}


def reverse(letter,T):
    # Apply j, then the scaled L of (7) on the entire exterior expansion.
    a=len(T)-1
    ans=Counter()
    for j,t in enumerate(T):
        u,L=add(letter,t),T[:j]+T[j+1:]
        ans[u,L]+=(-1)**j*factor(a)
        for i,z in enumerate(L):
            for (p,q),c in inverse(u,z).items():
                s,N=insert(q,L[:i]+L[i+1:])
                if s:
                    ans[p,N]+=(-1)**(i+j)*s*c
    return {z:c for z,c in ans.items() if c}


def evaluation(letter,T):
    # Compute the same highest-coordinate slice by the pair rule (8).
    a=len(T)-1
    d=a-1
    w=lambda r:(-1)**r*factor(a)//(a*comb(d,r))
    ans=Counter()
    if letter[0]:
        for i,p in enumerate(T):
            if p[0]==d:
                ans[T[:i]+T[i+1:]]+=(-1)**i*factor(a)
    for i,j in combinations(range(len(T)),2):
        x,y=T[i],T[j]
        tail=add(add(x[1:],y[1:]),letter[1:])
        if sum(tail)>d:
            continue
        q=(d-sum(tail),)+tail
        s,N=insert(q,T[:i]+T[i+1:j]+T[j+1:])
        if s:
            ans[N]+=(-1)**(i+j-1)*s*(w(d-y[0])-w(d-x[0]))
    return {z:c for z,c in ans.items() if c}


@cache
def dstar(u,T):
    # Differentiate the high slot with each low slot once. Each word of
    # weight u occurs with multiplicity u! in the directional derivative.
    units=powers(len(u),1)
    scale=prod(factorial(r) for r in u)
    out=Counter()
    for word in product(units,repeat=len(T)):
        if weight(word)!=u:
            continue
        v=tuple(add(t,e) for t,e in zip(T,word))
        if len(set(v))==len(v):
            out[tuple(sorted(v))]+=scale*sign(v)
    return out


def verify_columns(a,h):
    # Every source weight in the specified block, including multiplicities.
    target=tuple((a*a+h-1-i)//h for i in range(h))
    inputs=[]
    for T in combinations(powers(h,a-1),a+1):
        letter=sub(target,weight(T))
        if min(letter)>=0:
            inputs.append((letter,T))
    idx={z:i for i,z in enumerate(inputs)}
    ambient=[(sub(target,weight(T)),T) for T in combinations(powers(h,a-1),a)
             if min(sub(target,weight(T)))>=0]
    rows={z:i for i,z in enumerate(ambient)}
    M=np.zeros((len(rows),len(inputs)),np.int64)
    JstarM=np.zeros((len(inputs),len(inputs)),np.int64)
    for i,(x,T) in enumerate(inputs):
        values=reverse(x,T)
        assert {L:c for (u,L),c in values.items() if u[0]==a}==evaluation(x,T)
        check=Counter()
        for (u,L),c in values.items():
            M[rows[u,L],i]=c
            for k,v in dstar(u,L).items():
                check[k]+=c*v
            for e in powers(h,1):
                j=e.index(1)
                if u[j]:
                    s,Z=insert(sub(u,e),L)
                    if s:
                        JstarM[idx[e,Z],i]+=s*u[j]*c
        assert not any(check.values())
    print('a',a,'h',h,'weight',target,'columns',len(inputs),'rows',len(rows))
    return M,JstarM


def rank(A):
    # Elimination over a prime gives a lower bound. Every missing dimension
    # is certified over the integers by an independent rational null vector.
    p=2147483647
    assert all(p%k for k in range(2,isqrt(p)+1))
    assert p*p+p<2**63
    M=A%p
    r=0
    pivots=[]
    for j in range(M.shape[1]):
        nz=np.flatnonzero(M[r:,j])
        if not len(nz):
            continue
        s=r+nz[0]
        M[[r,s]]=M[[s,r]]
        M[r,j:]=(M[r,j:]*pow(int(M[r,j]),-1,p))%p
        M[r+1:,j:]=(M[r+1:,j:]-M[r+1:,j,None]*M[r,j:])%p
        pivots.append(j)
        r+=1
    for k in range(M.shape[1]):
        if k in pivots:
            continue
        z=[0]*M.shape[1]
        z[k]=1
        for i in reversed(range(r)):
            z[pivots[i]]=-sum(int(w)*t for w,t in zip(M[i],z))%p
        def recover(t):
            v,w,b,c=p,t,0,1
            while 2*w*w>p:
                q=v//w
                v,w,b,c=w,v-q*w,c,b-q*c
            return Fraction(w,c)
        rationals=[recover(t) for t in z]
        m=lcm(*(v.denominator for v in rationals))
        candidate=[int(v*m) for v in rationals]
        assert candidate[k]==m
        assert all(sum(int(x)*v for x,v in zip(row,candidate))==0 for row in A)
    return r


if __name__=='__main__':
    for a,h in [(3,3),(4,3),(5,3)]:
        mat,small=verify_columns(a,h)
        print('reverse rank',rank(mat),'compressed rank',rank(small))
    print('All inverses, coefficient slices and D*Lj identities verified exactly.')
