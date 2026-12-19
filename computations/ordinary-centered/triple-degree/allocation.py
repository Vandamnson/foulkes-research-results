"""All strip requests in the new range, including the unused copy at odd steps."""
from collections import Counter,defaultdict
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'cap-separation'))
from matching import profiles,allocation,repair,ways

def demand(a,j):
    p=a+j
    c=(j+1)//2
    N=a+1-c
    E=a-1-j+c
    assert p>=9 and N>=8 and E<=min(p-4,N-1)
    bins=defaultdict(list)
    for t in range(1,j+1):
        if (j,t)==(2,1):continue
        e=a-j-t
        if e<2:continue
        for alpha in profiles(e,e):
            v,beta=allocation(j,t,alpha)
            assert sum(beta)==a-1-j+v and beta[0]<=E-1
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
            assert g<b<=u-2 and p>=q>=u+2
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
    if j%2:
        deg=N-2
        if deg%2==0:spare=(2,)*(deg//2)
        elif deg>=9:spare=(3,3,3)+(2,)*((deg-9)//2)
        else:
            assert deg==7
            spare=(3,2,2)
        assert sum(spare)==deg
        assert (c-1,spare) not in bins and (c-1,spare) not in new
        assert p-1>=N>=2
    return len(bins),paired,len(new),requests,int(bool(j%2))


def conditions(a,j):
    p=a+j
    N=a+1-(j+1)//2
    E=3*a-p-N
    assert p>=11 and N>=8
    assert 2*(N+E-p+6)<=3*N-2
    if j==0:assert E==p-1==N-2
    if j==1:assert E==p-2==N-1
    if j>=2:assert E<=p-4 and (E==p-4)==(j==2) and E==N-2+j%2
    if E==N-1:
        assert 4*(N-1)-2*(N+2)>=N
        assert 3*(N-3)>=N+2
        assert 2*(N+2)<=3*N-2 and 3*(N-1)-4>N+2

if __name__=='__main__':
    n=0
    for a in range(11,1001):
        for j in range(a-2):
            conditions(a,j)
            n+=1
    print('cutoffs checked',n)
    print('a bins paired repairs requests spare-profiles')
    total=[0]*5
    for a in range(11,33):
        vals=[sum(v) for v in zip(*(demand(a,j) for j in range(2,a-2)))]
        total=[x+y for x,y in zip(total,vals)]
        print(a,*vals,flush=True)
    print('total',*total,flush=True)
