"""Check the raised equations and the slot bounds on labeled polynomial spaces."""
from collections import Counter
from itertools import product
from math import comb,prod
from operators import powers,weight,rank,steps,clean
assert __debug__


def column(M,q):
    ans=Counter()
    for i,m in enumerate(M):
        for j in range(1,len(m)):
            if m[j]:
                v=list(m)
                v[j-1]+=1
                v[j]-=1
                ans[j,M[:i]+(tuple(v),)+M[i+1:]]+=m[j]
    for pairs in product(*(steps(m,q) for m in M)):
        u,r,w=zip(*pairs)
        ans[0,(weight(u),)+r]+=prod(w)
    return clean(ans)


def check(n,c,h,q):
    groups=Counter()
    buckets={}
    for M in product(powers(h,c),repeat=n):
        wt=weight(M)
        if wt==tuple(sorted(wt,reverse=True)):
            buckets.setdefault(wt,[]).append(M)
    for wt,ms in sorted(buckets.items()):
        good=[]
        boundary=[]
        bad=[]
        for M in ms:
            R=sorted(m[0] for m in M)
            col=column(M,q)
            if any(x>=i*q for i,x in enumerate(R,1)):
                bad.append(col)
            elif any(x+R[0]>=i*q for i,x in enumerate(R[1:],2)):
                boundary.append(col)
            else:
                good.append(col)
        # Each prohibited coordinate must have coefficient zero on the joint kernel.
        r=rank(good)
        assert rank(good+boundary+bad)==r+len(boundary)+len(bad)
        null=len(good)-r
        groups.update(dict(columns=len(ms),bad=len(bad),saved=len(boundary),kernel=null))
        if null:
            t=min(q-1,c//n)
            for k in range(1,n+1):
                required=k*(c+1)-q*k*(k+1)//2+(k-1)*t
                assert sum(wt[1:k+1])>=required
    print((n,c,h,q),len(buckets),*(groups[k] for k in ("columns","bad","saved","kernel")),flush=True)
    return groups


def one_slot(n,c,h,q):
    # Compare the direct differentiation expansion with ordered selections
    # after paying q-r transfers at each slot. All slots are selected here.
    assert n*q<=c
    checked=0
    for M in product(powers(h,c),repeat=n):
        for r in range(1,q):
            if min(m[0] for m in M)<r:
                continue
            direct=Counter()
            for p in product(*(steps(m,q) for m in M)):
                u,w,f=zip(*p)
                z=weight(u)
                if z[0]>=r:
                    direct[(z[0]-r,)+z[1:],w]+=comb(z[0],r)*prod(f)
            factored=Counter()
            for beta in powers(n,r):
                col=[]
                for b,m in zip(beta,M):
                    x=(m[0]-b,)+m[1:]
                    coeff=comb(q,b)*prod(range(m[0]-b+1,m[0]+1))
                    col.append([(u,v,g*coeff) for u,v,g in steps(x,r-b)])
                for parts in product(*col):
                    u,w,f=zip(*parts)
                    for rest in product(*(steps(v,q-r) for v in w)):
                        z,N,g=zip(*rest)
                        factored[weight(u+z),N]+=prod(f)*prod(g)
            assert direct and clean(direct)==clean(factored)
            checked+=1
    print("partial derivative",n,c,h,q,checked)
    return checked


if __name__=="__main__":
    print("(slots, degree, letters, power) weights columns excluded extra-excluded kernel")
    total=Counter()
    for args in [(3,2,3,1),(4,3,2,1),(3,3,3,2),(4,4,2,2),(3,5,2,2),
                 (3,4,3,2),(3,5,2,3),(3,6,2,3),(3,7,2,3),(3,7,2,4)]:
        total.update(check(*args))
    assert min(total.values())>0
    for args in [(2,4,3,2),(2,6,3,3),(2,8,2,4),(3,6,2,2)]:
        one_slot(*args)
