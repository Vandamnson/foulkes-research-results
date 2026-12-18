"""Compare the mixed transfer operator on words to the branching spectrum."""
from collections import Counter,defaultdict
from functools import cache
from itertools import product,combinations_with_replacement
from math import prod,factorial

def partitions(k,m,size=None):
    if not k:
        if size is None or size==0:yield ()
        return
    for x in range(min(m,m if size is None else size)+1):
        for t in partitions(k-1,x,None if size is None else size-x):
            yield (x,)+t

def children(r):
    return product(*(range(y,x+1) for x,y in zip(r,r[1:])))

def linear(r):
    return sum(x-y for i,x in enumerate(r) for y in r[i+1:])

def c(r):
    return sum(x*x for x in r)+linear(r)

def energy(r,z):
    h=sum(r)-sum(z)
    v=sorted(z+(h,),reverse=True)
    D=[sum(r[:i])-sum(v[:i]) for i in range(1,len(r))]
    assert min(D)>=0 and linear(r)>=linear(z)
    E=c(r)-c(z)-h*h
    cost=sum((x-y)**2 for x,y in zip(r,v))
    price=2*sum((x-y)*s for x,y,s in zip(v,v[1:],D))
    assert E>=cost+price and E-cost-price==linear(r)-linear(z)
    for i in range(1,len(r)):
        if v[i-1]>max(h,v[i]):
            assert all(0<=r[j]-z[j]<=D[i-1] for j in range(i))
            assert 2*(v[i-1]-v[i])*D[i-1]<=E
    return E

@cache
def standard(r):
    if not any(r):return 1
    return sum(standard(r[:i]+(x-1,)+r[i+1:])
               for i,x in enumerate(r) if x>(r+(0,))[i+1])

def dimension(r):
    pairs=[(i,j) for i in range(len(r)) for j in range(i+1,len(r))]
    d,s=divmod(prod(r[i]-r[j]+j-i for i,j in pairs),prod(j-i for i,j in pairs))
    assert not s
    return d

def branch(k,n):
    spectrum=defaultdict(Counter)
    for r in partitions(k,n,n):
        for z in children(r):
            h=n-sum(z)
            spectrum[h][energy(r,z)]+=standard(r)*dimension(z)
    return spectrum

def neighbors(w,k):
    # Directly apply the two matrix units in both orders, g = 0.
    out=Counter()
    for j in range(1,k):
        for x,y in ((0,j),(j,0)):
            for i,u in enumerate(w):
                if u!=x:continue
                t=w[:i]+(y,)+w[i+1:]
                for l,v in enumerate(t):
                    if v==y:out[t[:l]+(x,)+t[l+1:]]+=1
    return list(out.items())

def traces(k,n,h,order):
    traces=[0]*(order+1)
    for suffix in combinations_with_replacement(range(1,k),n-h):
        # Position permutations conjugate all starts of identical content.
        start=(0,)*h+suffix
        count=factorial(n)//prod(factorial(t) for t in Counter(start).values())
        dist={start:1}
        edges={}
        for i in range(order+1):
            traces[i]+=count*dist.get(start,0)
            if i==order:break
            nxt=defaultdict(int)
            for w,a in dist.items():
                if w not in edges:edges[w]=neighbors(w,k)
                for v,b in edges[w]:nxt[v]+=a*b
            dist=nxt
    return traces

if __name__=='__main__':
    print('k max-width interlacing-pairs nonzero-energy')
    for k,m in [(2,24),(3,16),(4,10),(5,8),(6,6)]:
        count=pos=0
        for r in partitions(k,m):
            for z in children(r):
                E=energy(r,z)
                count+=1
                pos+=E>0
        print(k,m,count,pos,flush=True)
    print('k max-degree words h-blocks distinct-eigenvalues-per-block-summed traces')
    for k in range(2,6):
        words=blocks=values=tests=0
        for n in range(1,7):
            spec=branch(k,n)
            assert sum(sum(dist.values()) for dist in spec.values())==k**n
            words+=k**n
            for h in range(n+1):
                ev=spec[h]
                # If r eigenvalues are predicted, moments through 2r test the
                # trace of the square of their monic annihilator. Hermiticity
                # then gives spectral support, and lower moments fix weights.
                m=2*len(ev)
                expected=[sum(y*x**i for x,y in ev.items()) for i in range(m+1)]
                assert traces(k,n,h,m)==expected
                blocks+=1
                values+=len(ev)
                tests+=m+1
        print(k,6,words,blocks,values,tests,flush=True)
