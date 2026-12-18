"""Exact polarized shear construction in up to three letters.

Every site is (x,y,z).  A sorted tuple denotes the SUM over all site
permutations, including repetitions.  Work with integer coefficients.
"""
from collections import Counter
from itertools import combinations,permutations,product
from math import comb,factorial,prod
from random import Random
from functools import cache

zero=(0,0,0)
P=(1,0,0)

def clean(c):
    return {k:v for k,v in c.items() if v}

def key(a):
    return tuple(sorted(a))

def add(k,i,j):
    a=list(k)
    e=list(a[i])
    e[j]+=1
    a[i]=tuple(e)
    return tuple(a)

def insert(m,cols,other=None):
    """Expand the minor, or the minor times the scalar pivot with its update."""
    out=Counter()
    changes=[(other,cols,1)]
    if other is not None:
        for j,i in enumerate(cols):
            changes.append((i,cols[:j]+(other,)+cols[j+1:],-1))
    for pivot,t,sgn in changes:
        for a,b in m.items():
            e=a if pivot is None else add(a,pivot,0)
            out[add(e,t[0],1) if len(t)==1 else add(add(e,t[0],1),t[1],2)]+=sgn*b
            if len(t)==2:out[add(add(e,t[1],1),t[0],2)]-=sgn*b
    return clean(out)

def formula(N,H,powers,cols):
    w=len(cols)
    f=N-len(powers)
    g=w-f
    assert 0<=f<=w
    R=H+2
    S=H+2+g%2
    base=tuple((i,0,0) for i in powers)
    seed=base+(zero,)*f+((R,0,0),(S,0,0))
    full=Counter()
    for I in combinations(range(w),g):
        m={seed:1}
        slot=len(powers)
        for i,c in enumerate(cols):
            m=insert(m,c,N if i in I else slot)
            if i not in I:slot+=1
        assert slot==N
        for a,b in m.items():
            assert a[N][0]>=R and a[N+1][0]>=S
            assert all(sum(t)>0 for t in a)
            full[key(a)]+=b
    src=Counter()
    m={base+(P,)*f:1}
    for c in cols:m=insert(m,c)
    for a,b in m.items():
        src[key(a)]+=b
    return clean(full),clean(src),R+g,S

def act(m,i,j):
    v=Counter()
    for k,n in m.items():
        for a,b in enumerate(k):
            if not b[i]:continue
            c=list(b)
            c[i]-=1
            c[j]+=1
            v[key(k[:a]+(tuple(c),)+k[a+1:])]+=b[i]*n
    return clean(v)

def top(full,H,B):
    # Coefficient of T^B after quotienting by the large free scalar powers.
    # Choose the columns at sites 1 and 2 explicitly, keeping the others
    # as a full permutation sum.  The two high scalar powers must be there.
    out=Counter()
    for k,n in full.items():
        for i,u in enumerate(k):
            if u[1:]!=(0,0):continue  # Y_1=0
            for j,v in enumerate(k):
                if i==j:continue
                rest=tuple(a for b,a in enumerate(k) if b!=i and b!=j)
                if max(a[0] for a in rest)>H+1:continue
                assert u[0]+v[0]<=B
                if u[0]+v[0]<B:continue
                assert v[1:]==(0,0)
                out[rest]+=n*(-1)**v[0]
    return clean(out)

@cache
def orbit(a,values):
    if not a:return 1
    ans=0
    # Permanent via expansion in the first physical site.
    for b,u in Counter(a).items():
        k=list(a)
        k.remove(b)
        ans+=u*prod(v**e for v,e in zip(values[0],b))*orbit(tuple(k),values[1:])
    return ans

def evaluate(m,v):
    return sum(c*orbit(k,v) for k,c in m.items())

def split_value(c,i,v):
    x,y,z=v[i]
    a,b,d=v[c[0]]
    if len(c)==1:return x*b-a*y
    e,g,h=v[c[1]]
    return x*(b*h-d*g)-a*(y*h-z*g)-e*(b*z-d*y)

def direct(v,powers,cols,H):
    N=len(v)-2
    g=len(cols)-(N-len(powers))
    ans=0
    for order in permutations(range(N+2)):
        vals=tuple(v[i] for i in order)
        factor=prod(vals[i][0]**p for i,p in enumerate(powers))
        factor*=vals[N][0]**(H+2)*vals[N+1][0]**(H+2+g%2)
        for I in combinations(range(len(cols)),g):
            j=len(powers)
            term=factor
            for i,c in enumerate(cols):
                term*=split_value(c,N if i in I else j,vals)
                if i not in I:j+=1
            ans+=term
    return ans

def main():
    st=Counter()
    rng=Random(24017)
    for N in (2,3,4,5):
        for w in range(1,5):
            for f in range(min(w,N-1)+1):
                l=N-f
                g=w-f
                for H in (0,1,2):
                    for sample in range(5):
                        cols=tuple(tuple(rng.sample(range(l),rng.randint(1,min(l,2)))) for _ in range(w))
                        occ=Counter(i for c in cols for i in c)
                        powers=tuple(rng.randint(int(occ[i]<=1),H+1) for i in range(l))
                        full,src,R,S=formula(N,H,powers,cols)
                        assert not any(act(full,i,j) for i,j in ((1,0),(2,0),(2,1)))
                        projected=top(full,H,R+S)
                        kept={a:b for a,b in projected.items() if all(sum(e)>1 or e==P for e in a)}
                        factor=2*(-1)**R*comb(w,g)
                        assert kept=={a:b*factor for a,b in src.items()}
                        assert all(sum(k[0] for k in a)==sum(powers)+f+R+S for a in full)
                        st['polynomial recoveries']+=1
                        st['nonzero inputs']+=int(bool(src))
                        st['nonzero two-row inputs']+=int(bool(src) and any(len(c)>1 for c in cols))
                        st['both shear terms used, nonzero input']+=int(bool(src) and 0<f<w)
                        st['all shear terms on free sites, nonzero input']+=int(bool(src) and f==w)
                        st['projection removed terms']+=int(projected!=kept)
                        if N<=3 and sample==2:
                            v=tuple(tuple(rng.randint(-3,4) for _ in range(3)) for _ in range(N+2))
                            assert evaluate(full,v)==direct(v,powers,cols,H)
                            st['independent ordered permutation evaluations']+=1
                            orbit.cache_clear()
    # Degree-one transverse inputs cannot be left among the free slots.
    full,src,R,S=formula(2,0,(0,),((0,),))
    assert src and not full
    for name,c in sorted(st.items()):print(name,c)
    print('Retaining a lone transverse singleton fails in the example N=2, w=f=1.')

if __name__=='__main__':main()

