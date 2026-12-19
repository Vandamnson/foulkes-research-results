"""Enumerate the labelled choices and invert them, preserving all degree ties."""
from collections import Counter, defaultdict
from itertools import accumulate, combinations_with_replacement
from criterion import criterion, family


def routes(a,i,j,alpha,c,T):
    g=i-a
    R=j+1
    for t in range(T,a+1):
        if any(t<v<=t+g for v in alpha):
            continue
        rest=tuple(v-g if v>t else v for v in alpha)
        L=sum(v>t for v in rest)
        assert len(set(rest))==len(set(alpha)) and all(c<v<=a for v in rest)
        for y in range(c+1,min(R,T)+1):
            x=R-y+g*L
            if not c<x<=T or x==y or y in rest or x in rest:
                continue
            beta=tuple(sorted(rest+(x,y)))
            # Every common-receiver transfer is injective at that step.
            w=R-y
            for v in alpha:
                if v>t:
                    assert v-w>=g and v>t+g
                    w+=g
            assert w==x and sum(beta)+(i-j-1)==i+sum(alpha)
            yield t,x,y,beta


def recover(a,i,t,x,y,beta):
    g=i-a
    assert beta.count(x)==beta.count(y)==1 and x!=y
    alpha=tuple(v+g if v>t else v for v in beta if v not in (x,y))
    j=x+y-g*sum(v>t for v in beta)-1
    return j,alpha


def check(a,h,g,r,s,values,length):
    i=a+g
    mu=(i,)*r+(s,)*(h-r-1)
    k=criterion(a,i,mu)
    assert k.passes()
    lo,hi=k.bounds()
    M=list(accumulate(mu))
    targets=Counter()
    seen=defaultdict(set)
    stats=Counter()
    for size in range(length+1):
        for alpha in combinations_with_replacement(values,size):
            assert all(k.c<v<=i for v in alpha)
            if any(u>v for u,v in zip(accumulate((i,)+alpha[::-1]),M)):
                continue
            for j in range(h,a+1):
                q=j-1-size
                if not q<=k.d-i-sum(alpha)<=q*k.c:
                    continue
                u = sum(v>k.t0 for v in alpha)
                assert len({v for v in alpha if v<=k.t0})+u<=k.f and u<=k.u
                count=0
                for t,x,y,beta in routes(a,i,j,alpha,k.c,k.t0):
                    assert recover(a,i,t,x,y,beta)==(j,alpha)
                    assert len(beta)<=k.p and sum(beta)<=k.d
                    assert (t,x,y) not in seen[beta]
                    seen[beta].add((t,x,y))
                    targets[beta]+=1
                    stats["shift"]+=int(any(v>t for v in alpha))
                    stats["tied shift"]+=int(any(v>t and alpha.count(v)>1 for v in alpha))
                    count+=1
                assert count>=lo,(k,j,alpha,count)
                stats["inputs"]+=1
                stats["arcs"]+=count
                if not stats["min out"] or count<stats["min out"]:
                    stats["min out"]=count
    stats["max in"]=max(targets.values())
    assert stats["max in"]<=hi
    print((a,h,g,r,s),"A,B",lo,hi,dict(sorted(stats.items())),flush=True)


if __name__=="__main__":
    check(30,30,1,2,1,tuple(range(8,32)),1)
    check(50,49,2,2,1,(13,15,20,24,25,26,34,38,39,45,49,50,51,52),2)
    check(120,118,3,3,2,(30,54,60,90,93,101,120,122,123),2)
    check(120,120,4,4,2,(31,57,63,91,123,124),3)
    # Three shifted degrees, including two already equal.
    j,alpha=120,(123,124,124)
    route=next(r for r in routes(120,124,j,alpha,30,90) if r[0]==100 and r[2]==60)
    assert recover(120,124,*route)==(j,alpha)
    print("illustration",(j,alpha),route)
    k=family(8)
    alpha=(k.a+1,)*15
    count=sum(1 for _ in routes(k.a,k.a+1,k.a,alpha,k.c,k.t0))
    assert count>=k.bounds()[0]
    print("16 top sites",k.a,"choices",count,"A,B",k.bounds())
