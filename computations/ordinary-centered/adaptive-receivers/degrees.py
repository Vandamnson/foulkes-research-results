"""Trace every degree and projection in selected finite trees independently of the cost cache."""
from collections import Counter
from fractions import Fraction as Q
from math import ceil
from schedule import c,cost
assert __debug__


def tree(p,u,H,eta):
    assert 0<u and 0<H
    if p==1:
        D=4+2*ceil(u/H)
        return (p,u,H,D-c(p),[])
    # Generate in the opposite direction from schedule.py.
    delta=eta*H/(p-1+eta)
    endpoint=u
    rounds=[]
    N=c(p)
    while endpoint>0:
        step=min(delta,endpoint)
        assert 0<step<H
        children=[tree(j,endpoint,H-step,eta) for j in reversed(range(1,p))]
        N+=c(p)+sum(c(p)+c(T[0])+T[3] for T in children)
        rounds.append((endpoint,step,children))
        endpoint-=step
    return p,u,H,N,list(reversed(rounds))


def audit(T,a,g,s,outside,seen):
    p,u,H,N,rounds=T
    f=ceil(u)
    b=a+g
    seen["stages"]+=1
    assert 1<=f<=g<a and a-s>=N+H+2*p and N>=c(p)
    assert all(cap-e>=N and e>=c(p) for e,cap in outside)
    if p==1:
        e=1
        k=0
        while e<a-s+f:
            j=min(f,e-1)
            assert a-1+g-j>=b-e
            e+=min(a-s-1,a-s+f-e)
            k+=2
            seen["one-position steps"]+=1
        assert e==a-s+f and k==2*(1+ceil(Q(f,a-s-1)))<=N
        assert N==2*(1+ceil(u/H))
        return
    assert g+s+c(p)<=b
    E=c(p)
    prev=0
    for v,delta,children in rounds:
        q=ceil(v)
        r=g-q
        change=q-prev
        assert prev==ceil(v-delta) and 0<=change<=delta+1
        assert s+g-prev+E==s+r+E+change
        if change==0:
            seen["repeated ceilings"]+=1
        if change>delta:
            seen["rounded upwards"]+=1
        for j,child in zip(reversed(range(1,p)),children,strict=True):
            j0,v0,H0,M,_=child
            assert j==j0 and v0==v and H0==H-delta>0
            K=E+c(p)
            shift=s+K+change
            assert K+c(j)+M<=N
            assert a-p>=shift
            assert a-shift>=M+H0+2*j
            assert s+K+max(0,r-p)>=s+r+E
            assert shift+max(0,r-p)>=s+r+E+change
            z=s+K+c(j)+r
            assert b-z>=M and a-s-K-c(j)+1>=p
            for h in range(j+1):
                assert h*(j+1)<=c(j)
                assert 0<=z+h-j<=b and z+h-j+(j+q-h)==s+K+c(j)+g<=b
                assert b-z+j-h-(j+q-h-1)==a-s-K-c(j)+1
                for v_old in range(h+1):
                    assert all(0<=e+K+h-j-v_old<=cap-M for e,cap in outside)
                    seen["projection degrees"]+=1
            new=tuple((e+K,d) for e,d in outside)+((z,b),)
            audit(child,a,g,shift,new,seen)
            E=K+c(j)+M
            assert all(ep+M<=e+E<=d for (e,d),(ep,_) in zip(outside,new[:-1],strict=True))
            assert z+M==s+r+E
            assert shift+r+M<=s+r+E+change<=b
            seen["returns"]+=1
        K=E+c(p)
        assert K<=N and a-p>=s+K+change
        assert s+K+max(0,r-p)>=s+r+E
        assert a-p+max(0,r-p)>=s+r+E+change
        assert b-s-K-r-(q-1)==a-s-K+1>=p
        E=K
        prev=q
        seen["rounds"]+=1
    assert E==N and prev==f


if __name__=="__main__":
    hist=Counter()
    for L in range(2,7):
        for H in [Q(1,3),Q(5,2),Q(37),Q(937,11)]:
            for rho in [Q(1,4),Q(3,4),Q(1),Q(6,5)]:
                eta=Q(5,4)
                u=H*rho
                T=tree(L,u,H,eta)
                D=cost(L,rho,eta)
                assert T[3]+c(L)==D
                a=max(16*L**3*(4*L+1),ceil(H)+D+2*L)
                g=ceil(u)+(L%2)
                s=a-ceil(H)-T[3]-2*L
                audit(T,a,g,s,((c(L),D),(c(L)+7,D+7),(c(L)+3,D+9)),hist)
                hist["roots"]+=1
        print("through L",L,"stages",hist["stages"],flush=True)
    print("counts",sorted(hist.items()))
    assert hist["returns"]==hist["stages"]-hist["roots"]
    assert hist["repeated ceilings"]>0 and hist["rounded upwards"]>0
