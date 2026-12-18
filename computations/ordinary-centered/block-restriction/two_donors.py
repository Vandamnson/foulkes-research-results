"""Check the full binary weights in (8) and (10), including nonzero kernels."""
from characters import cache,centered
from quotient import Eliminate,P
from random import Random
from math import prod

@cache
def profiles(d,y,start=(2,0)):
    # A multiset of raw power sums. The entries are (total degree, Y degree).
    if d==0:
        return ((),) if y==0 else ()
    if not 0<=y<=d:return ()
    return tuple(((h,t),)+rest for h in range(start[0],d+1)
                 for t in range(min(h,y)+1) if (h,t)>=start
                 for rest in profiles(d-h,y-t,(h,t)))

def wt(p,d,j):
    return sum(centered(p,tuple(x for x in (d-r,r) if x))
               for r in range(min(j,d-j)+1))

def sample(rng,n,free):
    z=[(rng.randrange(P),rng.randrange(P)) for _ in range(n-1-free)]
    z.append(tuple(-sum(row)%P for row in zip(*z)))
    if free:z.append((rng.randrange(P),rng.randrange(P)))
    e=[1]+[0]*n
    # Coefficients of the product of the n binary linear forms.
    for i,(x,y) in enumerate(z):
        for j in range(i+1,0,-1):e[j]=(x*e[j]+y*e[j-1])%P
        e[0]=x*e[0]%P
    @cache
    def power(h,t):
        return sum(pow(x,h-t,P)*pow(y,t,P) for x,y in z[:n-free])%P
    @cache
    def pol(profile):
        return prod(power(*u) for u in profile)%P
    return e,pol

def check(n,t,y,free):
    rng=Random(210713*n+1207*t+51*y+int(free))
    d=n+t
    if free:
        cols=[((j,),u) for j in range(n+1) for u in profiles(d,y-j)]
        dim=sum(wt(n-1,d,y-j) for j in range(n+1))
        loss=sum(wt(n-2,d-q,y-j) for q in range(n,d+1) for j in range(n,q+1))
    else:
        cols=[((i,j),u) for i in range(n+1) for j in range(i,n+1)
              for u in profiles(t,y-i-j)]
        dim=sum(wt(n,t,y-i-j) for i in range(n+1) for j in range(i,n+1))
        assert len(cols)==dim
        loss=0
    E=Eliminate()
    for _ in range(dim-loss+2):
        e,pol=sample(rng,n,free)
        E.add({k:prod(e[j] for j in donor)*pol(u)%P
               for k,(donor,u) in enumerate(cols)})
    print('derivative' if free else 'double',n,t,y,len(cols),dim,loss,len(E.rows),flush=True)
    assert len(E.rows)==dim-loss

if __name__=='__main__':
    print('map n excess Y columns source kernel rank')
    for n in (6,7,8,9,10):
        for t in range(n-5):
            for y in sorted({n,n+t//2}):
                if n+t<=10:check(n,t,y,True)
                check(n,t,y,False)
