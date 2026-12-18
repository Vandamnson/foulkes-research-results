"""Branch support, selection of g and the horizontal strip in Sections 4 and 8."""
from random import Random
from itertools import product
from casimir import partitions, children

def capacity(x,b):
    return b[0]-x[-1]-sum(max(u-v,0) for u,v in zip(x,b[1:]))

def add_strip(x,b,e,q):
    k=len(x)
    assert all(t+q<=z for t,z in zip(x,b)) and x[0]>=x[1]+q
    assert capacity(x,b)>=e+q
    y=list(x)
    need=e
    for i in range(k):
        upper=min(b[i]-q*(i==1),x[i-1] if i else b[0])
        c=min(need,upper-x[i])
        assert c>=0
        y[i]+=c
        need-=c
    assert not need and sum(y)==sum(x)+e
    assert all(t<=z for t,z in zip(y,b))
    assert all(t>=z>=u for t,z,u in zip(y,x,y[1:]+[0]))
    assert min(y[0],b[1])-y[1]>=q
    return y

def subsets(t):
    if not t:
        yield ()
        return
    for x in range(t[0]+1):
        for tail in subsets(tuple(min(y,x) for y in t[1:])):
            yield (x,)+tail

def choose(m,x,a):
    k=len(m)
    j=max(range(k),key=lambda i:m[i]-x[i])
    assert (m[j]-x[j])*k>=a
    g=j
    while g and 2*k*k*(x[g-1]-x[g])<a:g-=1
    assert 2*k*(m[g]-x[g])>=a
    assert not g or 2*k*k*(x[g-1]-x[g])>=a
    return g,j

def small(k,width):
    total=moves=bad=0
    choices=set()
    for m in partitions(k,width):
        if not m[-1]:continue
        for z in children(m+(0,)):
            a=sum(m)-sum(z)-1
            if a<2:continue
            for x in subsets(z):
                g,j=choose(m,x,a)
                choices.add(g)
                moves+=g!=j
                total+=1
            for charge in (0,1,m[-1]):
                b=tuple(t-charge for t in m)
                assert capacity(z,b)==sum(b)-sum(z)
            # Drop interlacing with m, keep branching to m[1:].
            # A support bound from total size alone can now fail.
            excess=m[0]-a-1
            v=list(m[1:]+(0,))
            v[0]+=excess
            assert sum(v)==sum(z)
            assert all(x>=u>=y for x,y,u in zip(v,v[1:],m[1:]))
            if v[0]>m[0]:
                assert m[1]>a+1
                bad+=1
    return total,moves,len(choices),bad

def exhaustive(k,width):
    total=strips=0
    for b in partitions(k,width):
        for x in subsets(b):
            mx=capacity(x,b)
            # Enumerate every full final shape and test its strip condition.
            sizes={sum(y)-sum(x) for y in product(*(range(u,v+1) for u,v in zip(x,b)))
                   if all(u>=v for u,v in zip(x,y[1:]))}
            assert sizes==set(range(mx+1))
            total+=1
            for q in range(1,1+min([x[0]-x[1]]+[z-t for t,z in zip(x,b)])):
                for e in range(mx-q+1):
                    add_strip(x,b,e,q)
                    strips+=1
    return total,strips

def families(k,rng,count):
    # At moderate integer scales mimic the deterministic bounds entering (16).
    choices=set()
    full=0
    for _ in range(count):
        a=10**8*k**3
        q=(k-1)*k*(k+1)+1
        charge=rng.randrange(1,1000)
        m=sorted((rng.randrange(2*a,10*a) for _ in range(k)),reverse=True)
        z=m.copy()
        t=a+1+rng.randrange(a//10)
        for i in rng.sample(range(k),k):
            take=min(t,m[i]-(m+[0])[i+1])
            z[i]-=take
            t-=take
        assert t==0 and sum(z)<=sum(m)-a-1
        x=sorted((rng.randrange(max(0,y-a//1000),y+1) for y in z),reverse=True)
        g,_=choose(m,x,a)
        choices.add(g)
        b=[y-charge for y in m]
        dec=10*(q+charge)
        rho=[max(0,t-dec) for t in x]
        rho[g]=x[g]+min(a//10000,(x[g-1]-x[g])//2 if g else a)
        assert rho==sorted(rho,reverse=True)
        sig=rho.copy()
        sig[0]+=q
        C=capacity(sig,b)
        assert C>=a+1-k*charge-sum(max(0,t-y) for t,y in zip(sig,z))
        d=a//100
        e=a-k-q-d
        y=add_strip(sig,b,e,q)
        full+=y[0]==b[0]
    return count,len(choices),full

if __name__=='__main__':
    print('k width nested-types walks-left distinct-g broader-bound-failures')
    for k,m in [(2,12),(3,8),(4,6),(5,5)]:print(k,m,*small(k,m),flush=True)
    print('k width pairs checked-strips')
    for k,m in [(2,10),(3,9),(4,7),(5,5)]:print(k,m,*exhaustive(k,m),flush=True)
    print('k simulations distinct-g fills-first-row')
    rng=Random(129)
    for k in (2,3,4,6,10,24,51):print(k,*families(k,rng,1200),flush=True)
