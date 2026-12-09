from itertools import product,permutations
from collections import Counter
from math import prod,factorial
def path(w,d,R):
    n=len(w)
    prefix=[0]
    for x in w:prefix.append(prefix[-1]+d-2*x)
    h=prefix[-1]
    assert h>=0
    k=prefix.index(min(prefix))
    v=w[k:]+w[:k]
    tail=R-sum(w)
    assert 0<=tail<=2*d
    # First append nothing, then consume up to d on each of two final steps.
    # At the penultimate step the height is at least 2d.
    v=(0,)+v+(0,min(tail,d),max(0,tail-d))
    height=0
    for x in v:
        assert 0<=x<=min(d,height),(w,d,R,v,height,x)
        height+=d-2*x
    assert sum(v)==R and height==(n+4)*d-2*R
    return v
checks=0
for d in range(1,7):
 for n in range(1,7):
    for w in product(range(d+1),repeat=n):
        j=sum(w)
        if 2*j>n*d:continue
        for R in range(j,(n+4)*d//2+1) if j==n*d//2 else [j]:
            path(w,d,R)
            checks+=1
print('Valid ordered paths:',checks,flush=True)
for a in range(15,101):
 n=a-12
 for b in [8*a+1,10*a,15*a,20*a,a*a]:
    D=b-8*a
    # weighted degrees of bracket-test denominators
    cls=[0]*3+[1]*4+[2]*5+list(range(3,n+3))
    c=Counter(cls)
    deg=[2*(a-c[x]) for x in cls]
    chain=[0,3,7]+list(range(12,a))
    for i in range(n):
        for j in chain[i:i+4]:deg[j]+=n-1-i
    rem=[b-deg[j]-(D if j>=12 else 0) for j in range(a)]
    assert min(rem)>=0
    totals=Counter()
    for x,v in zip(cls,rem):totals[x]+=v
    assert sum(rem)%2==0 and 2*max(totals.values())<=sum(rem),(a,b,totals)
print('Anchor multigraph padding constraints:',86*5,flush=True)
# Recursive Vandermonde interpolation check over a prime field.
P=1000003
for n in range(1,8):
    seen={}
    for perm in permutations(list(range(4,4+n))):
        v=(1,2,3)+perm
        for i in range(n):
            x,y,z,t=v[i:i+4]
            key=(perm[:i], (x-z)*(y-t)*pow((x-t)*(y-z),-1,P)%P)
            assert seen.setdefault(key,t)==t
    assert len(seen)==sum(factorial(n)//factorial(n-k) for k in range(1,n+1))
print('Cross-ratio interpolation nodes separated through n=7')
