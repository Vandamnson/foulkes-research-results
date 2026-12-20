"""Exact ranks in the labeled slot ring and its symmetric quotient."""
from collections import Counter
from functools import cache
from itertools import (combinations, combinations_with_replacement,
                       permutations, product)
from math import comb, gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


@cache
def powers(n,h):
    if n < 0:
        return ()
    if h==1:
        return ((n,),)
    return tuple((i,)+v for i in range(n+1) for v in powers(n-i,h-1))


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def eliminate(bank,v,coeff=None):
    """Eliminate a column over the rationals, clearing denominators."""
    rhs = {} if coeff is None else coeff
    def difference(x,f,y,g):
        z = {i:c*f for i,c in x.items()}
        for i,c in y.items():
            z[i] = z.get(i,0)-c*g
        return {i:c for i,c in z.items() if c}
    while v:
        i = max(v)
        if i not in bank:
            bank[i] = v,rhs
            return None
        w,b = bank[i]
        f,g = w[i],v[i]
        common = gcd(f,g)
        f,g = f//common,g//common
        v = difference(v,f,w,g)
        if coeff is not None:
            rhs = difference(rhs,f,b,g)
        common = gcd(*v.values(),*rhs.values())
        if common>1:
            v = {i:c//common for i,c in v.items()}
            rhs = {i:c//common for i,c in rhs.items()}
    return rhs


@cache
def symword(g):
    letters = tuple(j for j,c in enumerate(g) for _ in range(c))
    # The orbit sum spans this weight of W. Its normalization is arbitrary.
    return tuple(sorted(set(permutations(letters))))


def multiply(g,rows,symmetric):
    v = Counter()
    for word in symword(g):
        r = []
        for m,i in zip(rows,word):
            x = list(m)
            x[i] += 1
            r.append(tuple(x))
        v[tuple(sorted(r) if symmetric else r)] += 1
    return v


def basis(degrees,h,symmetric):
    if symmetric:
        assert len(set(degrees))==1
        return combinations_with_replacement(powers(degrees[0],h),len(degrees))
    return product(*(powers(d,h) for d in degrees))


def wedge_col(exterior,rows,symmetric):
    v = {}
    for j,g in enumerate(exterior):
        residual = exterior[:j]+exterior[j+1:]
        for target,count in multiply(g,rows,symmetric).items():
            v[residual,target] = (-1)**j*count
    return v


def koszul(deg,h,p,symmetric=False):
    a = len(deg)
    W = powers(a,h)
    def rank(k):
        bank = {}
        cols = 0
        for row in basis(tuple(d-k for d in deg),h,symmetric):
            for ext in combinations(W,k):
                col = wedge_col(ext,row,symmetric)
                if k>=2:
                    twice = Counter()
                    for (e,r),c in col.items():
                        for key,f in wedge_col(e,r,symmetric).items():
                            twice[key] += c*f
                    assert not any(twice.values())
                eliminate(bank,col)
                cols += 1
        return cols,len(bank)
    dim,down = rank(p)
    _,up = rank(p+1)
    value = dim-down-up
    assert value>=0
    return dim,down,up,value


def fill(a,p):
    assert p>=1
    s = tuple(range(1,a+1))
    rows = []
    if p%2==0:
        k = a//2
        if a%2:
            cols = [(i,k+i,2*k+3-2*i) for i in range(1,k+2)]
            cols += [(k+1+i,i,2*k+2-2*i) for i in range(1,k+1)]
        else:
            cols = [(i,k+i,2*k+1-2*i) for i in range(1,k+1)]
            cols += [(k+i,i,2*k+2-2*i) for i in range(1,k+1)]
        rows.extend(zip(*cols))
    while len(rows)<p+1:
        rows.extend((s,s[::-1]))
    assert len(rows)==p+1 and all(tuple(sorted(v))==s for v in rows)
    assert max(map(sum,zip(*rows)))==((a+1)*(p+1)+1)//2
    return p+((a+1)*(p+1)+1)//2


def syzygies(t,h,symmetric):
    bank = {}
    ans = []
    for m in basis(t,h,symmetric):
        for w in powers(len(t),h):
            rel = eliminate(bank,multiply(w,m,symmetric),{(w,m):1})
            if rel:
                ans.append(rel)
    return ans


def staircase(a,h,n):
    t = (n-1,)*a
    s = tuple(range(1,a+1))
    rels = syzygies(s,h,False)
    bank = {}
    for v in basis(tuple(n-1-j for j in s),h,False):
        for z in rels:
            col = {(w,tuple(add(x,y) for x,y in zip(m,v))):c for (w,m),c in z.items()}
            eliminate(bank,col)
    full = len(syzygies(t,h,False))
    assert len(bank)==full
    return len(rels),full


def presentation(a,h,d,symmetric):
    """Build all multiples of the first relations. Compare to the slot space."""
    W = powers(a,h)
    head = list(basis((a,)*a,h,symmetric))
    rels = syzygies((a,)*a,h,symmetric)
    bank = {}
    for t in combinations_with_replacement(W,d-1):
        for z in rels:
            col = {(tuple(sorted(t+(w,))),m):c for (w,m),c in z.items()}
            eliminate(bank,col)
    free = len(head)*comb(len(W)+d-1,d)
    dim = sum(1 for _ in basis((a+d,)*a,h,symmetric))
    assert free-len(bank)==dim
    return len(rels),free,len(bank),dim


def quotient(a,h,d,symmetric):
    """Remove a proper subspace of the square, then present its quotient."""
    W = powers(a,h)
    head = list(basis((a,)*a,h,symmetric))
    removed = set(head[::4])
    rels = syzygies((a,)*a,h,symmetric)
    relbank,images = {},{}
    for t in combinations_with_replacement(W,d-1):
        for z in rels:
            col = {(tuple(sorted(t+(w,))),m):c for (w,m),c in z.items() if m not in removed}
            eliminate(relbank,col)
    predicted = (len(head)-len(removed))*comb(len(W)+d-1,d)-len(relbank)
    for m in removed:
        for t in combinations_with_replacement(W,d):
            vec = {m:1}
            for w in t:
                new = Counter()
                for basis_m,c in vec.items():
                    for key,e in multiply(w,basis_m,symmetric).items():
                        new[key] += e*c
                vec = new
            eliminate(images,vec)
    dim = sum(1 for _ in basis((a+d,)*a,h,symmetric))
    assert predicted==dim-len(images)
    return len(removed),dim,len(images),predicted


if __name__=='__main__':
    print("a h n  staircase dimension  final kernel dimension")
    for a,h,n in [(2,2,4),(2,3,4),(3,2,5),(3,2,6)]:
        print(a,h,n,*staircase(a,h,n),flush=True)
    print("a h d symmetric  first relations  free  generated  at a+d")
    for a,h,d in [(2,2,3),(2,3,2),(3,2,2),(3,2,3)]:
        for sym in (False,True):
            print(a,h,d,sym,*presentation(a,h,d,sym),flush=True)
    print("a h d symmetric  removed  at a+d  actual multiples  quotient by projected relations")
    for a,h,d in [(2,3,2),(3,2,2),(3,2,3)]:
        for sym in (False,True):
            print(a,h,d,sym,*quotient(a,h,d,sym),flush=True)
    print("degree vector, h, p, symmetric, chain, outgoing, incoming, homology")
    for a in range(2,41):
        for p in range(1,21):
            fill(a,p)
    print("balanced rows checked for 2<=a<=40 and 1<=p<=20")
    for a,h,p in [(2,3,1),(3,2,1),(2,2,2),(3,2,2),(2,3,2),(2,2,3),(3,2,3)]:
        deg = (fill(a,p),)*a
        for sym in (False,True):
            res = koszul(deg,h,p,sym)
            assert res[-1]==0
            print(deg,h,p,sym,*res,flush=True)
    for a,h,p in [(2,3,2),(3,2,1),(3,2,2)]:
        deg = tuple(p+(p+1)*i for i in range(1,a+1))
        res = koszul(deg,h,p)
        assert res[-1]==0
        print(deg,h,p,False,*res,flush=True)
    res = koszul((3,3),3,1,True)
    assert res[-1]==1
    print("boundary",(3,3),3,1,True,*res)
