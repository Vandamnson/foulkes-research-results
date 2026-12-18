"""Combinatorial check of the two-row comparison, including the collision at (p,p)."""
from collections import defaultdict,Counter
from functools import cache

@cache
def profiles(e,top):
    if e==0:return ((),)
    return tuple((g,)+rest for g in range(2,min(e,top)+1)
                 for rest in profiles(e-g,g))

def upper(a,s,j):
    if j==0:return a+2
    return a-(j-1)//2

def separation(p,N,E):
    if E<=0:return True
    if not(p>=7 and E<=p-4 and E<=N-3 and N>=6):return False
    L=p+N+E
    first=p-3
    second=p-2
    # Maximum remaining degree for each of the two tests.
    return (L-first-1<=2*N-1 and L-N-2<N+first-1
            and L-N-1<N+second-1 and 2*(L-(2*second-2))<=3*N-2)

def allocation(j,t,alpha):
    D=(j+1)//2
    i=t if t<=D else t-D
    v=D-i
    g=alpha[0]
    b=g+t+v-1
    assert j>=2 and 0<=v<=(j-1)//2 and b>=g+1
    return v,(b,)+alpha[1:]

def repair(j,t,alpha):
    D=(j+1)//2
    assert t>D and j-t==alpha[0] and j>=6
    v=2*D-t
    h=(j+v-2)//2
    k=j+v-1-h
    assert 0<=v<D and k-h<D-1
    assert k>h>alpha[0]
    return v,(k,h)+alpha[1:]

def ways(p,u,b,lam):
    # Count actual horizontal-strip chains from (p-1,2) to lam,
    # first adding b boxes and then u.
    A,B,C=lam
    assert A+B+C==2*p+(u+b+1-p)
    count=0
    for h in range(min(2,C)+1):
        for y in range(min(A-(p-1),b-h)+1):
            f=p-1+y
            r=2+b-y-h
            if f>=p-1>=r>=2>=h and A>=f>=B>=r>=C>=h:
                count+=1
    return count

def capacity(a,s,j):
    p=a+j
    D=(j+1)//2
    N=upper(a,s,j)
    E=s+2-j+(j-1)//2
    assert separation(p,N,E)
    targets=defaultdict(list)
    for t in range(1,j+1):
        if j==2 and t==1:continue
        q=a+t
        e=s+2-j-t
        if e<2:continue
        for alpha in profiles(e,e):
            v,beta=allocation(j,t,alpha)
            assert beta[0]<=E-1 and sum(beta)==s+1-j+v
            targets[v,beta].append((q,alpha))
    extra=set()
    odd=0
    terms=overlap=0
    for (v,beta),assignments in targets.items():
        u=a-v
        b=beta[0]
        assert len(assignments)<=2
        overlap+=len(assignments)==2
        demand=Counter()
        for q,alpha in assignments:
            g=alpha[0]
            assert p>=q>=u+2 and b<=u-4
            for x in range(g+1):
                for y in range(min(p-q,g-x)+1):
                    z=g-x-y
                    if z>q:continue
                    lam=(p+x,q+y,z)
                    demand[lam]+=1
                    terms+=1
        for lam,num in demand.items():
            cap=ways(p,u,b,lam)
            if j==2:
                assert lam[0]+lam[2]>p and cap>=2
                cap-=1
            if num<=cap:continue
            assert num==2 and cap==1 and lam==(p,p,0)
            q,alpha=max(assignments)
            w,gamma=repair(j,q-a,alpha)
            assert (w,gamma) not in targets and (w,gamma) not in extra
            assert sum(gamma)==s+1-j+w
            assert ways(p,a-w,sum(gamma[:2]),lam)>=1
            extra.add((w,gamma))
            odd+=j%2
    return sum(map(len,targets.values())),overlap,len(extra),odd,terms

def main():
    print('a s profiles paired repairs odd-repairs pieri-terms')
    total=[0]*5
    for s in range(0,32):
        a=max(7,s+4)
        vals=[sum(col) for col in zip(*(capacity(a,s,j) for j in range(2,s+2)))]
        if not vals:vals=[0]*5
        total=[x+y for x,y in zip(total,vals)]
        print(a,s,*vals,flush=True)
    assert total[2]>total[3]>0
    print('total',*total)
    for a in range(7,100001):
        s=a-4
        for j in set((0,1,2,3,s+1,a-5)):
            if j>s+1:continue
            p=a+j
            N=upper(a,s,j)
            E=2*a+2+s-p-N
            assert separation(p,N,E)
    print('parameter endpoints through 100000')
if __name__=='__main__':main()
