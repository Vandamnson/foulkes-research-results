"""Support and tangent tests in Theorem 2. No interpolation is assumed."""
from itertools import product, permutations
from collections import Counter
from random import Random
from markers import contract, random_test


def verify(r, d, m, C):
    p,res = divmod(sum(d),r)
    h = r+1
    assert not res and sum(m)==p-h and all(m[i] for i in C)
    t = (h,)+tuple(x+y for x,y in zip(d,m))
    good = (h,)+m

    def full(a):
        return any(a[i+1]==t[i+1] for i in C)

    def bad(a):
        return a[0]==1 or (a[0]==0 and full(a)) or (a[0]==h and a!=good)

    counts = Counter()
    for a in product(*(range(x+1) for x in t)):
        w = sum(a)-p
        if w==0 and bad(a):
            counts['values'] += 1
        elif w==1 and a[0]==1 and full(a):
            counts['negative'] += 1
            for i,k in enumerate(a):
                if k:
                    b = a[:i]+(k-1,)+a[i+1:]
                    assert sum(b)==p and bad(b)
                    counts['arrows'] += 1
        elif w==-r and a[0]==1:
            counts['positive'] += 1
            if r==1 and (2,)+a[1:]==good:
                counts['conflict'] += 1
        else:
            continue
        # Simultaneous exponents a on the first line and good on
        # an orthogonal line would require a_i+good_i <= t_i.
        assert any(x+y>k for x,y,k in zip(a,good,t))

    print('r',r,'degrees',d,'bad values',counts['values'],
          'negative',counts['negative'],'positive',counts['positive'],
          'negative tangent arrows',counts['arrows'],
          'positive tangent conflicts',counts['conflict'])
    assert (counts['conflict']>0)==(r==1)
    assert all(counts[key] for key in ('negative','positive','values'))


def ordinary_edges(n,word):
    # The solver contracts the edges in this orientation. Reconstruct
    # the determinant signs without using the mask recurrence.
    order=[]
    while len(order)<n:
        def priority(i):
            return sum(sum(u in e for u in order) for e in word if i in e)
        order.append(max((i for i in range(n) if i not in order),key=priority))
    return [tuple(sorted(e,key=lambda i:order.index(i) if i<n else n)) for e in word]


def direct(n,t,word):
    edges=ordinary_edges(n,word)
    out=Counter()
    # Test every determinant term directly, on a small instance.
    for colors in product(list(permutations((0,1,2))),repeat=len(edges)):
        v=[[0,0] for _ in range(n+len(t))]
        sign=1
        for triple,e in zip(colors,edges):
            for c,i in zip(triple,e):
                if c!=2:
                    v[i][c]+=1
            if triple[1]!=(triple[0]+1)%3:
                sign=-sign
        bad=[s for s in v[:n] if s!=[1,1]]
        if len(bad)>1 or (bad and bad[0][0] not in (0,3)):
            continue
        exp = v[n:]+(bad or [[1,1]])
        out[sum((x+16*y)<<(8*i) for i,(x,y) in enumerate(exp))]+=sign
    return {m:c for m,c in out.items() if c}


if __name__=='__main__':
    for r in range(1,7):
        # p=h+1. One marked high slot, another r-1 sites of the
        # same degree, and a final unmarked slot of degree r.
        d=(r+1,)*r+(r,)
        verify(r,d,(1,)+(0,)*r,{0})
    verify(2,(3,3,2,2),(1,1,0,0),{0,1})
    verify(3,(4,4,4,3,3),(1,1,0,0,0),{0,1})
    rng=Random(723)
    t=(1,1,1)
    # With two main positions, all three edges use both, giving
    # symmetries. With three positions one edge is internal.
    nonzero=0
    for n in (2,3,4):
        for _ in range(3):
            word=random_test(n,t,rng)
            v=direct(n,t,word)
            assert v==contract(n,word,t)
            nonzero+=int(bool(v))
    print('direct expansions agreeing',9,'nonzero',nonzero)
    assert nonzero
