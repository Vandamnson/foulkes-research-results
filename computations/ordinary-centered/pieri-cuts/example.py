"""Exact Pieri cut dimensions for one ordinary comparison, using integer row operations."""
from collections import defaultdict
from functools import cache
from itertools import product
from math import prod,gcd

a=4
shape=(12,6,2)

@cache
def letters(n,k=3):
    if k==1:return ((n,),)
    return tuple((i,)+t for i in range(n+1) for t in letters(n-i,k-1))

def basis(n,d,wt,lo=0):
    if not n:
        if not any(wt):yield ()
        return
    vv=letters(d)
    for i in range(lo,len(vv)):
        z=tuple(x-y for x,y in zip(wt,vv[i]))
        if min(z)>=0:
            for v in basis(n-1,d,z,i):yield (vv[i],)+v

def tensor():
    for u in letters(a):
        v=tuple(x-y for x,y in zip(shape,u))
        if min(v)>=0:
            for y in basis(a,a,v):yield y+(u,)

def change(w,i,j):
    z=list(w)
    z[j]-=1
    z[i]+=1
    return tuple(z)

def raises(w,extra=False):
    t=len(w)-int(extra)
    out=defaultdict(int)
    for i in range(2):
        for k,h in enumerate(w):
            if h[i+1]:
                z=w[:k]+(change(h,i,i+1),)+w[k+1:]
                out[i,tuple(sorted(z[:t]))+z[t:]]+=h[i+1]
    return out

def omega(w):
    # Exchange letters of the last factor and one earlier factor.
    old,u=w[:-1],w[-1]
    out=defaultdict(int)
    for k,h in enumerate(old):
        for i,j in product(range(3),repeat=2):
            if u[i] and h[j]:
                new=tuple(sorted(old[:k]+(change(h,i,j),)+old[k+1:]))
                out[new+(change(u,j,i),)]+=u[i]*h[j]
    return out

def lift(w):
    out=defaultdict(int)
    for inds in product(*(tuple(i for i,c in enumerate(h) if c) for h in w)):
        old=[]
        for h,i in zip(w,inds):
            z=list(h)
            z[i]-=1
            old.append(tuple(z))
        u=tuple(inds.count(i) for i in range(3))
        out[tuple(sorted(old))+(u,)]+=prod(h[i] for h,i in zip(w,inds))
    return out

def mul(w):
    return {tuple(sorted(w)):1}

def combine(vectors):
    out=defaultdict(int)
    for c,v in vectors:
        if c:
            for k,x in v.items():out[k]+=c*x
    return {i:x for i,x in out.items() if x}

def apply(f,v):
    return combine((x,f(k)) for k,x in v.items())

def primitive(v):
    if not v:return {}
    d=gcd(*v.values())
    return {k:x//d for k,x in v.items()}

def kernel(columns):
    pivots={}
    for j,w in enumerate(columns):
        z={j:1}
        while w:
            i=max(w)
            if i not in pivots:
                pivots[i]=(w,z)
                break
            u,v=pivots[i]
            x,y=u[i],-w[i]
            w=combine(((x,w),(y,u)))
            z=combine(((x,z),(y,v)))
            g=gcd(*w.values(),*z.values())
            if g>1:
                w={i:q//g for i,q in w.items()}
                z={i:q//g for i,q in z.items()}
        if not w:yield primitive(z)

def highest(cols,extra=False):
    items=list(cols)
    return [{items[k]:x for k,x in v.items()} for v in kernel([raises(c,extra) for c in items])]

def rank(cols):
    return len(cols)-len(list(kernel(cols)))

def content(t):
    return sum(j*(j-1-2*i)//2 for i,j in enumerate(t))

def spaces():
    X=highest(basis(a,a+1,shape))
    Y=highest(tensor(),True)
    Z=highest(basis(a+1,a,shape))
    assert (len(X),len(Y),len(Z))==(3,14,4)
    eigs={content(shape)-content(nu)-content((a,)):nu for nu in letters(a*a)
          if all(i>=q>=j for i,j,q in zip(shape,shape[1:]+(0,),nu))}
    assert len(eigs)==sum(all(i>=q>=j for i,j,q in zip(shape,shape[1:]+(0,),nu)) for nu in letters(a*a))
    oy=[apply(omega,y) for y in Y]
    groups=[]
    for c,nu in sorted(eigs.items()):
        coords=list(kernel([combine(((1,z),(-c,y))) for z,y in zip(oy,Y)]))
        if coords:
            g=[primitive(combine((s,Y[i]) for i,s in v.items())) for v in coords]
            groups.append((nu,g))
    total=sum((g for nu,g in groups),[])
    assert rank(total)==len(total)==len(Y)
    images=[primitive(apply(lift,x)) for x in X]
    assert rank(images)==len(X) and rank(total+images)==len(Y)
    return images,groups,Z

def run():
    images,groups,Z=spaces()
    print('a b lambda source middle target')
    print(a,a+1,shape,len(images),sum(len(g) for nu,g in groups),len(Z))
    print('predecessor dimension projected-source-rank multiplication-rank')
    for nu,g in groups:
        other=[u for v,b in groups if v!=nu for u in b]
        print(nu,len(g),rank(other+images)-len(other),rank([apply(mul,h) for h in g]))
    costs=[a**3-content(shape)+content(nu)+content((a,)) for nu,g in groups]
    assert min(costs)==32 and max(costs)==66
    print('cost range',min(costs),max(costs),'target cutoff',a*(a+1))
    print('size cuts least-slack maximum-supported-source tight')
    count=0
    for size in range(len(groups)+1):
        rows=[]
        for mask in range(1<<len(groups)):
            if mask.bit_count()!=size:continue
            cut=[h for i,(_,g) in enumerate(groups) if mask>>i&1 for h in g]
            demand=len(images)+len(cut)-rank(images+cut)
            cap=rank([apply(mul,h) for h in cut])
            assert cap>=demand
            rows.append((cap-demand,demand))
        count+=len(rows)
        print(size,len(rows),min(x for x,y in rows),max(y for x,y in rows),sum(x==0 for x,y in rows),flush=True)
    print('all cuts',count,'identity choice rank',rank([apply(mul,x) for x in images]))
if __name__=='__main__':run()
