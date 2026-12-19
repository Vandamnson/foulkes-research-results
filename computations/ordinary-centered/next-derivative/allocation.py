"""Recount allocations at s=a-3 and check protection of the first later step."""
from collections import Counter,defaultdict
from comparison import M,step
from steps import partitions,skew,strips,zprod
from matching import profiles,allocation,repair,ways

def demand(a,j):
    p=a+j
    c=(j+1)//2
    N=a+1-c
    E=a-2-j+c
    assert p>=9 and N>=6 and E<=N-2
    bins=defaultdict(list)
    for t in range(1,j+1):
        if (j,t)==(2,1):continue
        e=a-1-j-t
        if e<2:continue
        for alpha in profiles(e,e):
            v,beta=allocation(j,t,alpha)
            assert sum(beta)==a-2-j+v and beta[0]<=E-1
            bins[v,beta].append((t,alpha))
    requests=paired=0
    new=set()
    for (v,beta),inputs in bins.items():
        u=a-v
        assert len(inputs)<=2
        paired+=len(inputs)==2
        b=beta[0]
        targets=Counter()
        for t,alpha in inputs:
            g=alpha[0]
            q=a+t
            assert g<b<=u-3 and p>=q>=u+2
            for i in range(g+1):
                for k in range(min(p-q,g-i)+1):
                    z=g-i-k
                    if z<=q:
                        targets[p+i,q+k,z]+=1
                        requests+=1
        for shape,count in targets.items():
            slots=ways(p,u,b,shape)
            if j==2:
                assert slots>=2
                slots-=1
            if slots>=count:continue
            assert shape==(p,p,0) and count==2 and slots==1
            t,alpha=max(inputs)
            w,other=repair(j,t,alpha)
            assert w==v and (w,other) not in bins and (w,other) not in new
            assert sum(other)==sum(beta) and ways(p,u,sum(other[:2]),shape)
            new.add((w,other))
    return len(bins),paired,len(new),requests

def first(a):
    p=a+1
    need=ties=0
    for x in range(1,p-3):
        for y in range(min(p-4-x,x)+1):
            for tail in partitions(p-4-x-y,p,3):
                mu=(p+x,p+y)+tail
                wanted=skew(mu,(p,p))
                if not wanted:continue
                avail=sum(skew(nu,(p-1,2)) for nu in strips(mu,p-1))
                assert wanted<=avail<=zprod(p-1,p,mu)
                assert (p-1,p-2) not in set(strips(mu,p-1))
                need+=1
                ties+=x==y
    return need,ties

if __name__=='__main__':
    print('a bins paired repairs requests')
    total=[0]*4
    for a in range(9,33):
        vals=[sum(v) for v in zip(*(demand(a,j) for j in range(2,a-1)))]
        total=[x+y for x,y in zip(total,vals)]
        print(a,*vals,flush=True)
    print('total',*total,flush=True)
    print('first later step a positive-demand equal-upper-rows')
    for a in range(9,15):print(a,*first(a),flush=True)
    print('a b shape source target outer-change inner-change charge')
    for a,mu in ((9,(11,8,7)),(10,(12,9,8))):
        K,C,Q,_,_=step(a,0,mu)
        print(a,a+1,(a*(a+1)-sum(mu),)+mu,M(a,a+1,mu),M(a+1,a,mu),K,C,Q)
