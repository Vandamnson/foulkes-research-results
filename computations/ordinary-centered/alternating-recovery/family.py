"""A family of highest vectors and adjacent multiplicities via two expansions."""
from collections import Counter
from functools import cache
from itertools import permutations
from operators import powers,parity
assert __debug__


def family(n,a,g=1):
    from matchings import threshold
    assert 1<=g and 4*n>11*g+1 and 2*g<=a
    assert a%2==0 and a>=16*n and n>=4
    lam=((8*n+g)*a-36*n+1,a+4*n+4,a+2)+(a-8*n+2,)*(a-4)+(1,)
    assert sum(lam)==a*(a+g) and tuple(sorted(lam,reverse=True))==lam
    seed=[(0,0),(1,1)]+[(0,j) for j in range(1,a-1)]
    pool={tuple(sorted(t)) for t in seed}
    assert len(pool)==a
    for p in seed:
        for j,k in enumerate(p):
            if k:
                assert tuple(sorted(p[:j]+(k-1,)+p[j+1:])) in pool
    counts=Counter(i for s in seed for i in s)
    # One determinant and the initial row minors of the common symmetric factor.
    rows=[counts[i]+1 for i in range(a)]
    used=[0]*a
    for length,start,m in [(a-1,0,a-8*n)]+[(3,3*i,2) for i in range(4*n)]:
        for j in range(length):
            used[start+j]+=m
            rows[j]+=m
    d=a-2-4*n
    assert max(used)<=d
    rows[0]+=sum(d-i for i in used)
    rows[0]+=4*n*(a-1)
    rows[1]+=4*n
    rows[0]+=(g-1)*a
    assert tuple(rows)==lam
    # A Vandermonde matrix on distinct values of P4/P2^2 after removing
    # the common power of P2. Distinct denominators suffice.
    assert len({j*(a-j) for j in range(1,n+2)})==n+1
    assert sum(lam[1:])==a*a-8*a*n+36*n-1>=a*a//4+2*a-2
    tests=[sum(lam[1:k+1])<threshold(a,g,k) for k in (1,2,3)]
    assert tests==[False,False,True]
    print("n",n,"a",a,"g",g,"top four",lam[:4],"tail",sum(lam[1:]),"independent",n+1)


@cache
def wedge(k,c,bounds):
    # Direct distinct monomial selection. Only the last two weights need storage.
    y,z=bounds
    ds=[Counter() for j in range(k+1)]
    ds[0][0,0]=1
    for _,i,j in powers(3,c):
        for p in range(k,0,-1):
            for (u,v),w in ds[p-1].items():
                if i+u<=y and j+v<=z:
                    ds[p][u+i,v+j]+=w
    return ds[k]


@cache
def newton(k,c,wt):
    # Extract weights independently by the signed Newton recurrence.
    if min(wt)<0:
        return 0
    if k==0:
        return int(sum(wt)==0)
    total=0
    for i in range(1,k+1):
        for p in powers(3,c):
            t=tuple(x-i*y for x,y in zip(wt,p))
            if min(t)>=0:
                total+=(-1)**(i-1)*newton(k-i,c,tuple(sorted(t,reverse=True)))
    assert total>=0 and total%k==0
    return total//k


def multiplicity(mu,k,c,r):
    table=wedge(k,c,(mu[1]+2,mu[2]+2))
    ways=0
    for p in permutations(range(3)):
        for term in powers(3,r):
            t=tuple(x+j-i-y for i,(x,j,y) in enumerate(zip(mu,p,term)))
            if min(t)<0:
                continue
            v=table[t[1:]]
            assert v==newton(k,c,tuple(sorted(t,reverse=True)))
            ways+=parity(p)*v
    assert ways>=0
    return ways


def check(a,y,z):
    lam=(a*(a+1)-y-z-(a-3),y,z)+(1,)*(a-3)
    assert tuple(sorted(lam,reverse=True))==lam and sum(lam[1:])<a*a//4+2*a-2
    mu=tuple(x-1 for x in lam[:3])
    X=multiplicity(mu,a,a,0)
    E=multiplicity(mu,a,a-1,a)
    J=multiplicity(mu,a+1,a-1,1)
    assert E-J>=X>0
    print("a",a,"lambda",lam,"X E J and difference",X,E,J,E-J-X,flush=True)


if __name__=="__main__":
    for n in (4,5,8,10,15):
        for g in sorted({1,n//3}):
            family(n,16*n,g)
            family(n,16*n*n,g)
    for case in [(8,11,8),(10,14,10),(12,18,14),(12,24,15)]:
        check(*case)
