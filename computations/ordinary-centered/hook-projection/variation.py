"""Verify the two residual words by averaging binary rotations, including off-diagonal entries."""
from outside import first,cache,diagonal
from local import proj
from itertools import combinations_with_replacement
from math import comb,factorial,lcm


@cache
def convolution(columns):
    if not columns:return (1,)
    x,y,j=columns[0]
    delta=j-x
    tail=convolution(columns[1:])
    out=[0]*(len(tail)+x)
    for k in range(max(-delta,0),min(x,y-delta)+1):
        v=comb(x,k)*comb(y,k+delta)
        for i,a in enumerate(tail):
            out[i+k]+=v*a
    return tuple(out)


@cache
def rotation(columns):
    w=sum(x for x,y,j in columns)
    assert w==sum(y for x,y,j in columns)==sum(j for x,y,j in columns)
    s=convolution(columns)
    ans=sum((-1)**k*v*factorial(k)*factorial(w-k) for k,v in enumerate(s))
    assert ans*lcm(*range(1,w+2))==factorial(w+1)*proj(columns)
    return ans


def gram(A,B):
    assert [x+y for x,y in A]==[x+y for x,y in B]
    return rotation(tuple(sorted((x,y,j) for (x,y),(j,p) in zip(A,B))))


def check(b):
    d=first(b)
    n=len(d)
    tests=separated=0
    for j in (0,n-3,n-2,n-1):  # all distinct ordered types of a cyclic edge
        i=(j+1)%n
        for u in range(d[j]):
            for J in combinations_with_replacement([p for p in range(n) if p!=j],u):
                w=tuple(J.count(p) for p in range(n))
                for k in range(n):
                    if k in (j,i) or w[k]:continue
                    A=[(d[p]-(p==k)+d[j]*(p==i),w[p]) for p in range(n)]
                    A[j]=(0,b-1-u)
                    B=[(d[p]-(p==k),w[p]+d[j]*(p==i)) for p in range(n)]
                    B[j]=(d[j],b-1-u-d[j])
                    aa,az,za,zz=gram(A,A),gram(A,B),gram(B,A),gram(B,B)
                    assert aa>0 and zz>=0 and aa*zz>=az*za
                    assert diagonal(A,b-1)>0
                    tests+=1
                    if w[i]<u:
                        assert aa*zz>az*za
                        separated+=1
    print('b',b,'words',tests,'required rank two',separated)


if __name__=='__main__':
    for b in (18,20,24,38,52):check(b)
