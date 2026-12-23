"""The two tensor equations for two and three active positions on a central weight."""
from itertools import combinations,product
from math import comb,prod
from collections import Counter
from edges import rank
from operators import clean,parity
assert __debug__


def insert(t,M):
    if t in M:return 0,()
    w=(t,)+M
    return parity(w),tuple(sorted(w))


def test(a,r):
    h=len(r)-1
    d=[a-t for t in r]
    assert a%2 and h in (1,2) and min(d)>=1
    total=(a*h+sum(d))//2
    def words(D):
        return product(*(range(k+1) for k in D))
    def omit(t,i):
        return t[:i]+t[i+1:]
    H=[]
    for M in combinations(range(a+1),h):
        rem=total-sum(M)
        for V in words(d[:-1]):
            t=rem-sum(V)
            if 0<=t<=d[-1]:
                H.append((M,V+(t,)))
    # Span the allowed multiples of omega in (2).
    relations=[]
    for j,k in enumerate(r):
        for l in range(k+1):
            for V in words(omit(d,j)):
                b=total+l-a-sum(V)
                if h==1 and b:continue
                if h==2 and not 0<=b<=a:continue
                Q=() if h==1 else (b,)
                v=Counter()
                for i in range((a+1)//2):
                    I=(i,a-i)+Q
                    if len(set(I))==len(I):
                        v[j,l,tuple(sorted(I)),V]+=parity(I)*(-1)**i*comb(a,i)
                relations.append(clean(v))
    W=[]
    D=[]
    for M,V in H:
        w=Counter()
        for j,k in enumerate(r):
            for l in range(k+1):
                c,I=insert(V[j]+l,M)
                if c:w[j,l,I,omit(V,j)]+=c
        z=Counter()
        for bits in product((0,1),repeat=len(d)):
            c=prod(u if b else k-u for u,k,b in zip(V,d,bits))
            if not c:continue
            I=tuple(u-b for u,b in zip(V,bits))
            for k,t in enumerate(M):
                z[-1,t+sum(bits),omit(M,k),I]+=c*(-1)**k
        W.append(clean(w))
        D.append(clean(z))
    J=rank(relations,10009)
    assert J==len(relations)
    rw=rank(relations+W,10009)-J
    rd=rank(D,10009)
    joint=rank(relations+[w|z for w,z in zip(W,D)],10009)-J
    assert joint==len(H)
    print('a',a,'blocks',r,'H columns',len(H),'contraction rank',rd,
          'raising rank',rw,'combined rank',joint,'modulo 10009',flush=True)


if __name__=='__main__':
    for a,r in [(7,(1,1)),(9,(2,1)),(19,(2,2)),(19,(3,1)),
                (7,(1,1,1)),(7,(2,1,1)),(9,(2,2,1)),(11,(3,2,1))]:
        test(a,r)
