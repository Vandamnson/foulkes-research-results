"""Finite checks of the two divisions, including a symmetric ground W."""
from random import Random
from itertools import product
from functools import cache
assert __debug__
random=Random(505)


def dot(a,b):
    return sum(u*v for u,v in zip(a,b))


def times(M,x):
    return tuple(dot(row,x) for row in M)


def sample():
    return random.randrange(-10,11)


def pair():
    a,d,b=sample(),sample(),sample()
    det=a*d-b*b
    if not det: return pair()
    Q=((a,b),(b,d))
    J=((d,-b),(-b,a))
    v,w=(sample(),sample()),(sample(),sample())
    count=0
    for x,y in product(range(-3,4),repeat=2):
        u=(x,y)
        Qu=times(Q,u)
        q=dot(Qu,u)
        l,r=dot(u,v),dot(u,w)
        left=tuple(q*t-l*z for t,z in zip(v,Qu))
        right=tuple(q*t-r*z for t,z in zip(w,Qu))
        actual=dot(left,times(J,right))
        pred=q*(q*dot(v,times(J,w))-det*l*r)
        assert pred==actual
        count+=1
    return count


def alternating(N,rank):
    labels=[i%rank for i in range(N)]
    W={(i,j):sample() for i in range(N) for j in range(i+1)}
    P=[sample() for _ in range(N)]
    L=[[sample() for _ in range(N)] for _ in range(N)]
    # Determinant by subsets, position indexed by the remaining set of columns.
    @cache
    def det(mask):
        if not mask: return (1,)
        i=N-mask.bit_count()
        out=[0]*(N-i+1)
        sign=1
        for j in range(N):
            if (mask>>j)&1:
                g=sorted((labels[i],j),reverse=True)
                for k,c in enumerate(det(mask^(1<<j))):
                    out[k]-=sign*c*P[i]*W[tuple(g)]
                    out[k+1]+=sign*c*L[i][j]
                sign=-sign
        return tuple(out)
    ans=det((1<<N)-1)
    assert not any(ans[:N-rank])
    return ans[N-rank]!=0


if __name__=='__main__':
    print(sum(pair() for _ in range(100)),"pair identities after clearing det Q")
    total=exact=0
    for n in range(1,10):
        for r in range(1,n+1):
            for _ in range(5):
                total+=1
                exact+=alternating(n,r)
    print(total,"alternating determinants,",exact,"attaining the predicted order")
