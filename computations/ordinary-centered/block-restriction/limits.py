"""Tests of the endpoints, parity refinement and strict families."""
from characters import partitions,strips,free,centered,at,ordinary,weight
from random import Random
from direct import det

def endpoint():
    failures=[]
    count=0
    for n in range(7,30):
        s=n-5
        for d in range(n,2*n-4):
            # Test the inequality via all possible offending indices.
            for i in range(2,n-1):
                if i*(n-i)<=d+1:
                    assert d==2*n-5 and i in (2,n-2)
                    failures.append((n,i))
        for i in (2,n-2):
            p=n-2
            if i==2:
                assert 2*(p//2)<=2*s
            assert 2+(s+3)//2<=s+2
        if n<=15:
            for b in partitions(2*n-4,n-2,n-2):
                count+=1
                if any(j+x>=n for j,x in enumerate(b,1)):
                    assert b in ((n-2,n-2),(2,)*(n-2))
    print('endpoint degree lists checked',count,'extremal indices',len(failures))

def strict():
    print('a free-site gap lower-bound')
    for a in range(6,17,2):
        mu=(a+2,)+(2,)*(a-2)
        u=centered(a+1,mu)-centered(a,mu)
        # Only horizontal strips leaving (2,...,2) and (3,2,...,2)
        # are possible here. Compute the remainder by cycle traces.
        cost=sum(centered(a,v) for v in strips(mu,a+1))
        low=sum(1 for v in partitions(a-4,a-4,a-4) if v[-1]>=2)
        assert u-cost>=low>0
        if a==6:
            lam=(a*(a+1)-sum(mu),)+mu
            left=ordinary(a,a+1,lam)
            right=ordinary(a+1,a,lam)
            assert left>0 and right-left==u-cost
        print(a,u-cost,low,flush=True)
    weight.cache_clear()

def width():
    num=0
    for a in range(5,11):
        m=a+1
        for tail in partitions(2*a-5,3,a-3):
            mu=(m,3)+tail
            assert len(mu)<=a-1
            assert list(strips(mu,m))==[mu[1:]]
            assert not centered(a-1,mu[1:])
            num+=1
    print('width three, zero inner costs',num)

def parity():
    print('a s tail ordinary gap cap loss')
    for a,s,mu in [(9,4,(10,6,5,3)),(9,4,(11,5,5,3)),(10,5,(11,6,5,5))]:
        assert sum(mu)==2*a+2+s
        u=sum(mu[2:])
        assert u<=2*s and len(mu[2:])<=s and 3*u+sum(x%2 for x in mu[2:])>6*s
        gap,loss=at(mu,a,a+1)
        assert gap>=0
        print(a,s,mu,gap,loss,flush=True)
        weight.cache_clear()

def singular():
    rng=Random(27181)
    count=0
    for p in range(5,12):
        z=[tuple(rng.randint(-3,4) for _ in range(p)) for _ in range(p)]
        assert det(z)!=0
        for v in [(1,)*p,tuple(range(1,p+1))]:
            dep=[tuple(u*x for x in y) for u,y in zip(v,z)]
            dep[-1]=tuple(-sum(u) for u in zip(*dep[:-1]))
            assert det(dep)==0
            count+=1
    print('singular determinant checks',count)

if __name__=='__main__':
    endpoint()
    singular()
    width()
    strict()
    parity()
