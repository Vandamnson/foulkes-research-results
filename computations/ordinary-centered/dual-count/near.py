"""Independent extraction in the complementary alphabet. No external packages."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from math import comb
from small import ordinary, centered, sign, partitions, compositions


@cache
def monomials(n, t, r, odd, limit):
    # Count multisets (or sets) by site count and by excess over minimum t.
    # Pack weights in base greater than the maximum possible single component.
    base=n*t+limit+2*r+5
    def encode(v):
        return sum(x*base**i for i,x in enumerate(v))
    A=[[Counter() for e in range(limit+1)] for i in range(n+1)]
    A[0][0][0]=1
    for delta in range(limit+1):
        for v in compositions(t+delta,r):
            z=encode(v)
            for j in (range(n,0,-1) if odd else range(1,n+1)):
                for e in range(delta,limit+1):
                    target=A[j][e]
                    for w,m in A[j-1][e-delta].items():
                        target[w+z]+=m
    types=comb(r+t-1,t)
    for j in range(n+1):
        assert sum(A[j][0].values())==(comb(types,j) if odd else comb(types+j-1,j))
    return A[n],base


def extract(n,t,xi,odd,limit,center=True):
    # Weyl alternant and optionally multiplication by E.
    r=len(xi)
    if not r:return int(t==0 and (n<=1 or not odd))
    excess=sum(xi)-n*t
    if excess<0:return 0
    assert excess<=limit
    data,base=monomials(n,t,r,odd,limit)
    terms=[]
    for h in range(min(r,excess)+1 if center else 1):
        v=0
        for I in combinations(range(r),h):
            for pi in permutations(range(r)):
                weight=[x+pi[i]-i-int(i in I) for i,x in enumerate(xi)]
                if min(weight)>=0:
                    key=sum(x*base**i for i,x in enumerate(weight))
                    v+=sign(pi)*data[excess-h][key]
        assert v>=0
        terms.append(v)
    return sum((-1)**h*x for h,x in enumerate(terms))


def check():
    # Cross-check (18) using the independent formula (26).
    trials=Counter()
    for a in range(4,11):
        for k,d in [(2,1),(2,2),(3,1),(3,2)]:
            if k==3 and a>5:continue
            b=a+d
            w=a+k
            q=k-d
            limit=6 if d==1 else 4
            for N in range(limit+1):
                for sigma in partitions(q*a+N,min(a-2,3-d),w):
                    pad=sigma+(0,)*(a-1-len(sigma))
                    rho=tuple(w-x for x in reversed(pad) if x<w)
                    assert sum(rho)+w+N==a*b
                    odd=w%2
                    mu=(w,)*d+sigma
                    s=extract(a,q,sigma,odd,limit)
                    t=extract(b,k,mu,odd,limit)
                    assert s==ordinary(a,b,rho) and t==ordinary(b,a,rho),(a,b,rho,s,t)
                    upper=extract(a-1,q,sigma,odd,limit+q,False)
                    assert 0<=s<=upper and t>=s,(a,b,rho,s,t,upper)
                    trials[k,d,odd]+=1
            monomials.cache_clear()
            centered.cache_clear()
    print('comparisons by (k,d,W mod 2)',dict(sorted(trials.items())))
    print('labels',sum(trials.values()))


def ties():
    print('exact ties with k=2 and N=0')
    print('a | S T I_a | p_{>=2}(a)')
    for a in range(4,17,2):
        rho=(a+2,)*(a-2)+(2,)
        S=ordinary(a,a+1,rho)
        T=ordinary(a+1,a,rho)
        I=centered(a,rho)
        count=sum(1 for pt in partitions(a,a,a) if min(pt)>=2)
        print(a,'|',S,T,I,'|',count)
        assert S==T==1<I==count
        centered.cache_clear()


if __name__=='__main__':
    assert __debug__
    check()
    ties()

