"""Exact coefficient and binary-character checks of the first correction."""
from functools import cache
from itertools import combinations
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'binary-holes'))
from holes import character,raw,colored
from edge import plus
assert __debug__


def add(a,b,h=0,sign=1):
    assert h>=0
    for i in range(len(a)-h):
        a[i+h]+=sign*b[i]


def inv(a,b,K):
    v=[0]*(K+1)
    if min(a,b)<0:
        return v
    v[0]=1
    for k in (a,b):
        for j in range(1,k+1):
            plus(v,j)
    return v


def G(m,d,q,K):
    v=inv(m+d,d+q,K)
    add(v,inv(m+d+q,d,K),0,-1)
    return v


def hooks(v,p):
    v=v.copy()
    for i,n in enumerate(p):
        for j in range(n):
            plus(v,n-j+sum(w>j for w in p[i+1:]))
    return v


def horizontal(p,h):
    for removed in combinations(range(1,p[0]+1),h):
        cols=[sum(k>=j for k in p)-int(j in removed) for j in range(1,p[0]+1)]
        if cols!=sorted(cols,reverse=True):
            continue
        rest=tuple(sum(c>i for c in cols) for i in range(max(cols)))
        yield rest,removed


def predict(a,q,rho,l,K):
    p=sum(rho)
    R=a-p-l
    v=hooks(G(p,l,q,K),rho)
    main=v.copy()
    add(main,v,1,-1)
    corr=[0]*(K+1)
    x=G(p,l-1,q,K)
    y=G(p-1,l,q,K)
    old=hooks(x,rho)
    add(corr,old,R,-1)
    add(corr,old,R+2)
    for d,(i,) in horizontal(rho,1):
        add(corr,hooks(x,d),R-i+1)
        row=hooks(y,d)
        add(corr,row,R-i,-1)
        add(corr,row,R-i+2)
    for e,pair in horizontal(rho,2):
        add(corr,hooks(y,e),R+2-sum(pair))
    return main,corr


def products():
    n=0
    for q in range(1,13):
        for p in range(1,13):
            for l in range(9):
                K=70
                x=G(p,l-1,q,K)
                y=G(p-1,l,q,K)
                v=[0]*(K+1)
                add(v,x,1)
                add(v,y,0,-1)
                add(v,y,1)
                assert min(v)>=0
                n+=len(v)
    print('Remaining reciprocal inequality',n,'coefficients')


def main():
    products()
    groups=extra=points=changed=step=corrected=ties=0
    sample=[]
    for rho in [(1,),(2,),(3,),(4,),(5,),(6,),(1,1),(2,1),(2,2),
                (3,1),(3,2),(3,3),(4,1),(1,1,1)]:
        p=sum(rho)
        W=max(rho[0],2*rho[0]-3)
        for q,l in ((1,0),(2,0),(1,1),(2,1),(1,2),(3,0)):
            for a in (8,10,12,16,20):
                R=a-p-l
                if R<W or a<2+len(rho)+l:
                    continue
                bound=min(a-p-1,2*(R-W)+l+1)
                prev=R-W+l
                lead,corr=predict(a,q,rho,l,bound+1)
                assert min(corr[:bound+1])>=0
                size=a*(a+q-1)+l-p
                S=character(a,a+q-1,rho,(1,)*l)
                T=character(a+q,a-1,rho,(1,)*(l+q))
                groups+=1
                for j in range(bound+1):
                    B=j+comb(R,2)+sum(comb(v,2) for v in rho)
                    k=size-2*B
                    if B<rho[0] or k<0:
                        continue
                    gap=T[k]-S[k]
                    assert gap==lead[j]+corr[j],(a,q,rho,l,j,gap,lead[j],corr[j])
                    assert gap>=0 and (gap>0)==(j>=l+1)
                    points+=1
                    ties+=int(R==W)
                    if j==prev+1:
                        step+=1
                        corrected+=int(corr[j]>0)
                    if j>prev:
                        extra+=1
                        changed+=int(corr[j]>0)
                        if corr[j]>0 and len(sample)<5 and all(u[2]!=rho for u in sample):
                            sample.append((a,q,rho,l,j,S[k],T[k],lead[j],corr[j]))
            raw.cache_clear()
            colored.cache_clear()
    print('Groups',groups,'legal nonnegative-index weights',points,'R=W',ties)
    print('Extra weights',extra,'with nonzero correction',changed)
    print('First new degree',step,'with nonzero correction',corrected)
    print('(a,q,rho,l,J,source,target,leading,correction)')
    for v in sample:
        print(v)
    assert extra and changed and corrected


if __name__=='__main__':
    main()

