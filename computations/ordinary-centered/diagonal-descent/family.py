"""The two vectors on frames and the full determinant derivative at x=e_1."""
from math import prod
from itertools import permutations
from descent import parity,Counter,clean
assert __debug__


def determinant(M):
    # Integer elimination with a preceding pivot as exact divisor.
    M=[list(c) for c in M]
    sign=divisor=1
    for k in range(len(M)-1):
        r=next((i for i in range(k,len(M)) if M[i][k]),None)
        if r is None:return 0
        if k!=r:
            sign=-sign
            M[k],M[r]=M[r],M[k]
        for i in range(k+1,len(M)):
            for j in range(k+1,len(M)):
                num=M[i][j]*M[k][k]-M[i][k]*M[k][j]
                assert num%divisor==0
                M[i][j]=num//divisor
        divisor=M[k][k]
    return sign*M[-1][-1]


def multiply(P,Q):
    # Squarefree perturbation variables. A monomial is its bit mask.
    R=Counter()
    for i,c in P.items():
        for j,d in Q.items():
            if not (i&j):R[i|j]+=c*d
    return clean(R)


def frame(a):
    d=a-1
    V=[tuple((i+1)**j for j in range(d)) for i in range(a)]
    x=V[0]
    p=[(-1)**i*determinant(V[:i]+V[i+1:]) for i in range(a)]
    q=[m[0]*b for m,b in zip(V,p)]
    assert sum(q)==0 and all(p)
    P={0:1}
    for i in range(a):
        # Multilinearity kills two or more replacements by x.
        R={0:p[i]}
        for k in range(1,a):
            if k==i:continue
            W=V[:k]+[x]+V[k+1:]
            R[1<<(k-1)]=(-1)**i*determinant(W[:i]+W[i+1:])
        L={0:V[i][0]}
        if i:L[1<<(i-1)]=x[0]
        P=multiply(P,multiply(L,R))
    got=a*P[(1<<d)-1]
    assert got==2*a*q[0]*x[0]**d*prod(p[1:])!=0
    print('a',a,'frame derivative for product, sign',1 if got>0 else -1,'digits',len(str(abs(got))))


def signed_shift(p,indices):
    # Column j gets a perturbation in row p[j]. At the identity the
    # determinant is the product of one signed monomial plus 1 per cycle.
    R={0:1}
    unseen=set(indices)
    while unseen:
        i=min(unseen)
        cyc=[]
        while i in unseen:
            unseen.remove(i)
            cyc.append(i)
            i=p[i]
        if i==cyc[0]:
            R=multiply(R,{0:1,sum(1<<j for j in cyc):(-1)**(len(cyc)-1)})
    return R


def coefficient(a):
    d=a-1
    ans=0
    for p in permutations(range(d)):
        if p[0]==0:continue   # derivative in w_1 is absent
        # det(w,Z) at w=0, Z=(e_2,...,e_d)
        R={s:c for s,c in signed_shift(p,range(d)).items() if s&1}
        D=signed_shift(p,range(1,d))
        for _ in range(a-1):
            R=multiply(R,D)
        ans+=parity(p)*a*R[(1<<d)-1]
    assert ans==(a-2)*prod(range(a,2*a-2))>0
    print('a',a,'full determinant derivative for power sum',ans)


if __name__=='__main__':
    for a in (5,7,9,11,13):frame(a)
    for a in (5,7):coefficient(a)
