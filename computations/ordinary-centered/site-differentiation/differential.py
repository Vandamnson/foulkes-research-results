"""Check the centered differential and the shear construction by exact elimination."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement,product
from math import comb,gcd,prod

assert __debug__


@cache
def basis(n,c,w,least=()):
    if n==0:
        return ((),) if not any(w) else ()
    out=[]
    for t in product(*(range(j+1) for j in w)):
        if t<least or sum(t)>c:
            continue
        u=tuple(i-j for i,j in zip(w,t))
        if sum(u)>(n-1)*c or any(u[k]<0 for k in range(len(u))):
            continue
        out.extend((t,)+m for m in basis(n-1,c,u,t))
    return tuple(out)


def combine(u,x,v,y):
    out={k:n*x for k,n in u.items()}
    for k,n in v.items():
        out[k]=out.get(k,0)+y*n
    return {k:n for k,n in out.items() if n}


def insert(bank,v,w=None):
    if w is None:
        w={}
    while v:
        k=max(v)
        if k not in bank:
            bank[k]=v,w
            return None
        q,r=bank[k]
        a,b=q[k],-v[k]
        v=combine(v,a,q,b)
        w=combine(w,a,r,b)
        c=gcd(*v.values(),*w.values())
        if c>1:
            v={k:n//c for k,n in v.items()}
            w={k:n//c for k,n in w.items()}
    return w


def deriv(f,positive=False,full=False):
    out=Counter()
    for m,z in f.items():
        for i,t in enumerate(m):
            for j,k in enumerate(t):
                if not k:
                    continue
                r=list(t)
                r[j]-=1
                if not positive or any(r):
                    v=tuple(sorted(m[:i]+(tuple(r),)+m[i+1:]))
                    out[0,j,v]+=z*k
                if j>=(1 if full else 2):
                    r[j-1]+=1
                    v=tuple(sorted(m[:i]+(tuple(r),)+m[i+1:]))
                    out[1,j,v]+=z*k
    return {k:z for k,z in out.items() if z}


def centered(s,c,x,nu):
    piv={}
    for m in basis(s,c,(x,)+nu):
        f={m:1}
        w=insert(piv,deriv(f),f)
        if w:
            yield w


def diff(f):
    out=Counter()
    for m,z in f.items():
        if all(t[0] for t in m):
            v=tuple(sorted((t[0]-1,)+t[1:] for t in m))
            out[v]+=z*prod(t[0] for t in m)
    return {v:z for v,z in out.items() if z}


@cache
def terms(t):
    w=t[1:]
    for_v=[]
    for v in product(*(range(i+1) for i in w)):
        u=(t[0]+sum(v),)+tuple(i-j for i,j in zip(w,v))
        c=(-1)**sum(v)*prod(comb(i,j) for i,j in zip(w,v))
        for_v.append((u,v,c))
    return tuple(for_v)


def shear(f,b,s,q):
    out=Counter()
    for m,z in f.items():
        if any(not any(t) for t in m):
            continue
        for args in product(*(terms(t) for t in m)):
            w=tuple(sorted(u for u,v,c in args))
            a=tuple(map(sum,zip(*(v for u,v,c in args))))
            out[w,a]+=z*prod(c for u,v,c in args)
    g=Counter()
    for (w,a),c in out.items():
        if not c:
            continue
        assert sum(a)<=q
        e=(1,)+(0,)*len(a)
        l=tuple(tuple(int(i==j) for i in range(len(e)))
                for j,k in enumerate(a,1) for _ in range(k))
        t=tuple(sorted(w+(e,)*(b-s-sum(a))+l))
        g[t]+=c
    return {t:c for t,c in g.items() if c}


def test(s,c,x,nu):
    piv={}
    lifted=0
    q=max(nu,default=0)
    b=s+q
    for h in centered(s,c,x+s,nu):
        f=diff(h)
        if not f:
            continue
        if insert(piv,f) is None:
            g=shear(h,b,s,q)
            assert all(len(m)==b and all(1<=sum(t)<=c for t in m) for m in g)
            assert not deriv(g,True,True)
            assert diff(g)=={((0,)*(1+len(nu)),)*q+v:z for v,z in f.items()}
            lifted+=1
    expected=sum(1 for _ in centered(s,c-1,x,nu))
    assert lifted==expected
    return lifted


def run(s,c):
    stats=Counter()
    for x in range(c):
        for r in range(3):
            for w in combinations_with_replacement(range(1,c+1),r):
                if 2*(x+s)+sum(w)>(s-1)*c+1:
                    continue
                nu=w[::-1]
                n=len(basis(s,c,(x+s,)+nu))
                if n>260:
                    continue
                t=test(s,c,x,nu)
                stats['tests']+=1
                stats['columns']+=n
                stats['lifted']+=t
                stats['tight lifts']+=t*int(2*(x+s)+sum(w)==(s-1)*c+1)
                stats['two transverse rows']+=t*int(r==2)
    print(s,c,dict(stats),flush=True)
    basis.cache_clear()


if __name__=='__main__':
    for s,c in [(2,5),(3,4),(3,5),(3,6),(4,4),(4,5),(5,4)]:
        run(s,c)
