"""Verify the occupation map, and the grades and ranks of exterior components."""
from collections import Counter
from itertools import combinations,product
from math import comb,isqrt
from random import Random


def move(L,T,R,base):
    out={}
    for (j,t),c in L.items():
        if j==1 and T<=t<2*T and c>=R:
            key=(c,base+t-T)
            value=1
        else:
            key=(j,t+T if j>=R else t)
            value=c
        assert key not in out
        out[key]=value
    return out


def inverse(U,T,R,base):
    out={}
    for (j,t),c in U.items():
        if j>=R and t<base+T:
            assert c==1
            key=(1,t+T-base)
            value=j
        else:
            key=(j,t-T if j>=R else t)
            value=c
        assert key not in out
        out[key]=value
    return out


def character(L):
    # Multiset of factors Sym^c(Sym^j(V)), normalizing Sym^c(V).
    return Counter((c,1) if j==1 else (j,c) for (j,t),c in L.items())


def grade(L):
    return sum(t*c for (j,t),c in L.items())


def test(L,T,R,b):
    U=move(L,T,R,b)
    assert inverse(U,T,R,b)==L and character(U)==character(L)
    weight=sum(c for (j,t),c in L.items() if j==1 and T<=t<2*T and c>=R)
    shifted=sum(c for (j,t),c in L.items() if j>=R)
    assert 2*(grade(L)-grade(U))>=T*(weight-2*shifted)
    if weight and 4*shifted<=weight:
        assert 4*(grade(L)-grade(U))>=T*weight
        return 1
    return 0


def bands():
    total=saving=0
    for b in (0,-1):
        for T,R in product((1,2,4),(2,3,4)):
            keys=[(1,T),(1,2*T-1 if T>1 else T+1),
                  (R,b),(R,b+1),(R+1,b+T),(R+1,b)]
            for vals in product(range(6),range(6),range(3),range(3),range(3),range(3)):
                L={key:c for key,c in zip(keys,vals) if c}
                saving+=test(L,T,R,b)
                total+=1
    print('occupation lists',total,'nonempty bands satisfying savings test',saving)
    rng=Random(492305)
    big=0
    for a in (10**5,10**6,10**7):
        for T in (8,32,128,512):
            R=1+isqrt((a-1)//T)
            if 8*T*R>a:continue
            for b in (0,-1):
                for _ in range(8):
                    L={(1,i):rng.randrange(a//(2*T),a//T) for i in range(T,2*T)}
                    for _ in range(10):
                        j=rng.choice((2,3,R-1,R,R+1,2*R))
                        t=b+rng.randrange(2*T)
                        L[j,t]=rng.randint(1,max(1,a//(12*j)))
                    p=sum(j*c for (j,t),c in L.items())
                    n=sum(c for (j,t),c in L.items() if j==1 and c>=R)
                    if n*R<8*a:continue
                    assert p<=2*a and test(L,T,R,b)
                    big+=1
    print('larger cases at the prescribed threshold',big)
    assert big>=50


def det(M):
    if not M:return 1
    if len(M)==1:return M[0][0]
    return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in M[1:]])
               for i,x in enumerate(M[0]) if x)


def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def compound(M,k):
    indices=list(combinations(range(len(M)),k))
    return [[det([[M[i][j] for j in cols] for i in rows]) for cols in indices]
            for rows in indices]


def minors():
    rng=Random(61216)
    count=pairs=entries=0
    for s in range(1,8):
        while True:
            X=[[rng.randrange(-3,5) for j in range(s)] for i in range(s)]
            Y=[[rng.randrange(-4,3) for j in range(s)] for i in range(s)]
            if det(X)*det(Y):break
        graded=[[x*2**(i+1) for x in row] for i,row in enumerate(X)]
        for k in range(s+1):
            A=compound(X,k)
            assert mul(A,compound(Y,k))==compound(mul(X,Y),k)
            slots=list(combinations(range(1,s+1),k))
            assert compound(graded,k)==[[x*2**sum(slot) for x in row] for row,slot in zip(A,slots)]
            entries+=len(A)**2
            count+=1
            for l in range(s+1):
                assert len(A)*comb(s,l)<=4**s
                assert max(map(sum,slots))+sum(range(s-l+1,s+1))<=s*(s+1)
                pairs+=1
    print('compound matrices',count,'entries',entries,'exterior pairs',pairs)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    bands()
    minors()

