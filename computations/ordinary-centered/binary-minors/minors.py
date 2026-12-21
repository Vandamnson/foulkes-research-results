"""Minimum-weight expansion of the selected determinants, with all signs."""
from itertools import combinations, product, permutations
from collections import Counter
from math import perm,prod
from random import Random

def test(p,n,hs):
    offsets=sorted(product(range(p+1),repeat=2),key=lambda t:t[1]-t[0])
    rows=[h-j+k for h,(j,k) in zip(hs,offsets)]
    assert sorted(set(rows))==rows and 0<=rows[0]<=rows[-1]<=n
    # Expand by subsets of columns. Retain every term of minimum possible
    # weight, even when its signed coefficient has cancelled to zero.
    current={0:(0,1,1)}
    for row in rows:
        following={}
        for mask,(cost,coef,num) in current.items():
            for i,(j,k) in enumerate(offsets):
                if mask>>i&1:
                    continue
                h=row+j-k
                if not j<=h<=n-p+j:
                    continue
                v=perm(h,j)*perm(n-h,p-j)
                if (mask>>(i+1)).bit_count()%2:
                    v=-v
                key=mask|(1<<i)
                a,b,c=following.get(key,(10**15,0,0))
                newcost=cost+h*h
                if newcost<a:
                    following[key]=(newcost,v*coef,num)
                elif newcost==a:
                    following[key]=(newcost,b+v*coef,c+num)
        current=following
    cost,coef,num=current[(1<<len(rows))-1]
    want=ways=1
    for u in range(-p,p+1):
        block=[i for i,(j,k) in enumerate(offsets) if j-k==u]
        subtotal=0
        count=0
        for order in permutations(block):
            sign=(-1)**sum(i>j for r,i in enumerate(order) for j in order[r+1:])
            subtotal+=sign*prod(perm(hs[i],offsets[j][0])*
                              perm(n-hs[i],p-offsets[j][0]) for i,j in zip(block,order))
            count+=1
        want*=subtotal
        ways*=count
    assert cost==sum(h*h for h in hs) and coef==want!=0 and ways==num
    return num

def repeated(R,n):
    c=Counter()
    for ts in combinations(range(n+R),R):
        hs=[t-i for i,t in enumerate(ts)]
        s=sum(hs)
        if s%R:
            continue
        i=s//R
        gap=sum(h*h for h in hs)-R*i*i
        assert (gap==0)==(len(set(hs))==1) and gap>=0
        c[gap>0]+=1
    assert c[False]==n+1
    return sum(c.values())

def draw(p,g,rng):
    D=(p+1)**2
    J=2*p*(p+1)
    R=(p+1)*(g+p*(p+1))
    N=(D+2*p)*R+D*J
    # Load both boundaries to one below saturation, then pack the
    # remaining mass into as few interior indices as possible.
    mass=N-2*p*(R-1)
    counts=[]
    while mass:
        value=min(mass,rng.randint(max(1,R//2),R-1))
        counts.append(value)
        mass-=value
    for _ in range(J):
        assert len(counts)>=D
        rng.shuffle(counts)
        counts=[v-(i<D) for i,v in enumerate(counts) if v>(i<D)]

def main():
    rng=Random(56897)
    checked=0
    for p,end in [(1,10),(2,4),(3,2)]:
        D=(p+1)**2
        cases=ways=0
        for more in range(end+1):
            n=D+2*p-1+more
            hslist=combinations(range(p,n-p+1),D)
            if p==3:
                hslist=[tuple(sorted(rng.sample(range(p,n-p+1),D)))]
            for hs in hslist:
                ways+=test(p,n,hs)
                cases+=1
        print("p",p,"minors",cases,"least terms including ties",ways,flush=True)
        checked+=cases
    print("total minors",checked)
    print("equal-mean multiset tests",sum(repeated(r,n) for r,n in [(6,10),(8,8),(21,5)]))
    for p,g in product(range(1,21),range(1,9)):
        draw(p,g,rng)
    print("distinct group selection tests",20*8)
    print("All tests passed.")
if __name__=="__main__":
    main()
