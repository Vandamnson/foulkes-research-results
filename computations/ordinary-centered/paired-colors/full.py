"""Verify the normalized shift bound and the full-height finite range."""
from pairs import G,add,predict,character,raw,colored
from correction import hooks
from math import comb
from functools import cache
assert __debug__


def partitions(n,b):
    if n==0:
        yield ()
    for k in range(1,min(n,b)+1):
        for tail in partitions(n-k,k):
            yield (k,)+tail


def transpose(p):
    return tuple(sum(v>=i for v in p) for i in range(1,max(p,default=0)+1))


def bijection():
    total=0
    for b in range(15):
        for s in range(b+1,b+5):
            seen=set()
            for d in range(b+1):
                for p in partitions(d,d):
                    q=transpose((s+b-d,)+transpose(p))
                    assert sum(q)==s+b and max(q)<=b+1 and q not in seen
                    assert transpose(transpose(q)[1:])==p
                    total+=1
                    seen.add(q)
    print('Largest part construction',total,'choices',flush=True)


def shift():
    cases=tests=0
    for size in range(2,15):
        for tau in partitions(size,size):
            corners=[j for j,v in enumerate(tau) if v>=2 and (j+1==len(tau) or v>tau[j+1])]
            strips=set()
            for j in corners:
                i=tau[j]
                delta=list(tau)
                delta[j]-=1
                e=delta.copy()
                e[max(h for h,n in enumerate(e) if n==i-1)]-=1
                eps=tuple(v for v in e if v)
                assert eps not in strips
                strips.add(eps)
                for k in range(6):
                    Lmax=i-2-comb(k+1,2)
                    if Lmax<0:
                        continue
                    r=size-1+k
                    s=i-2-k
                    for q in (1,2,4):
                        t=G(r,0,q,Lmax+s)
                        y=t.copy()
                        add(y,t,1,-1)
                        d=hooks(y,delta)
                        a=hooks(y,eps)
                        cases+=1
                        for j in range(Lmax+1):
                            assert d[j]<=sum(a[:j+1])<=a[j+s],(tau,i,k,r,j,s,q)
                            tests+=1
    print('Disjoint strip and hook checks',cases,'shift inequalities',tests,flush=True)


def labels():
    cases=points=new=changed=0
    print('a q rho R endpoint leading first-correction higher gap')
    shapes=[(3,),(4,),(5,),(6,),(7,),(8,),(9,),(10,),
            (3,3),(4,2),(4,4),(5,1),(5,2),(6,1),(6,2),(6,3),(7,1),(7,2)]
    for rho in shapes:
        w=rho[0]
        W=max(w,2*w-3)
        for R in range(W,w+W-2):
            for q in ((1,2) if sum(rho)<=7 else (1,)):
                p=sum(rho)
                a=p+R
                K=R-1
                size=a*(a+q-1)-p
                index=comb(R,2)+sum(comb(j,2) for j in rho)
                lead,corr=predict(a,q,rho,0,K)
                S=character(a,a+q-1,rho,())
                T=character(a+q,a-1,rho,(1,)*q)
                if a==15 and q==1 and rho==(6,):
                    B=K+index
                    lam=(1+size-B,1+B,7)+(1,)*12
                    assert lam==(161,60,7)+(1,)*12 and sum(lam)==240
                    assert (S[size-2*B],T[size-2*B])==(211,539)
                cases+=1
                for j in range(K+1):
                    B=j+index
                    k=size-2*B
                    if B<w or k<0:
                        continue
                    gap=T[k]-S[k]
                    assert 0<=S[k]<=T[k] and gap>=lead[j] and (gap>0)==(j>=1)
                    points+=1
                    if j<=2*(R-W)+1:
                        assert gap==lead[j]+corr[j]
                    else:
                        new+=1
                        changed+=gap!=lead[j]+corr[j]
                    if j==K and q==1 and R==W:
                        print(a,q,rho,R,j,lead[j],corr[j],gap-lead[j]-corr[j],gap,flush=True)
                raw.cache_clear()
                colored.cache_clear()
    print('Groups',cases,'weights',points,'higher range',new,'nonzero higher term',changed)


if __name__=='__main__':
    bijection()
    shift()
    labels()

