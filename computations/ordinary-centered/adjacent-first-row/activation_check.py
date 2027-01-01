"""Finite integer tests for the common-direction donor filter.

No numerical tolerances or nonstandard packages are needed.
"""
from collections import defaultdict
from itertools import permutations, product
from math import factorial, prod


def compositions(n, m):
    if m == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for t in compositions(n-i, m-1):
                yield (i,) + t


def transfer(poly, choices):
    """Raw polynomials. Apply sum over choices (target,source)."""
    out = defaultdict(int)
    for word,c in poly.items():
        for t,s in choices:
            if word[s]:
                w = list(word)
                w[s] -= 1
                w[t] += 1
                out[tuple(w)] += c*word[s]
    return {w:c for w,c in out.items() if c}


def filter_gram(word, k, r, a):
    poly = {word+(0,)*r:1}
    for is_adjoint in (False,True):
        for i in range(k):
            choices = [(k*r+j,i*r+j) for j in range(r)]
            if is_adjoint:
                choices = [(s,t) for t,s in choices]
            for _ in range(a):
                poly = transfer(poly,choices)
    assert all(not any(w[k*r:]) for w in poly)
    return {w[:k*r]:v for w,v in poly.items()}


def filter_taylor(word,k,r,a):
    """Coefficient of prod_i (v_i w_i)^a in Y -> (I+v w^T)Y."""
    out = defaultdict(int)
    zero = (0,)*k
    cur = {(zero,zero,(0,)*(k*r)):1}
    for col,power in enumerate(word):
        for _ in range(power):
            nxt = defaultdict(int)
            for (v,w,letters),c in cur.items():
                l = list(letters)
                l[col] += 1
                nxt[v,w,tuple(l)] += c
                i,j = divmod(col,r)
                if v[i] >= a:
                    continue
                nv = list(v)
                nv[i] += 1
                for t in range(k):
                    if w[t] >= a:
                        continue
                    nw,nl = list(w),list(letters)
                    nw[t] += 1
                    nl[t*r+j] += 1
                    nxt[tuple(nv),tuple(nw),tuple(nl)] += c
            cur = nxt
    for (v,w,letters),c in cur.items():
        if v==w==(a,)*k:
            out[letters] += c*factorial(a)**(2*k)
    return dict(out)


def check_gram():
    for k,r,a,degree in ((2,2,1,5),(2,3,2,6),(3,2,1,5),(2,2,3,7)):
        grams = {}
        for word in compositions(degree,k*r):
            gram = filter_gram(word,k,r,a)
            assert gram==filter_taylor(word,k,r,a)
            grams[word]=gram
            if all(word[r*i]>=a for i in range(k)):
                assert gram.get(word,0)>0
            for target in gram:
                for i in range(k):
                    assert sum(word[r*i:r*(i+1)])==sum(target[r*i:r*(i+1)])>=a


        for src,terms in grams.items():
            for tgt,c in terms.items():
                assert c*prod(map(factorial,tgt))==grams[tgt][src]*prod(map(factorial,src))
        print('(k, r, A, deg)',(k,r,a,degree),
              'columns',len(grams),'nonzero',sum(map(bool,grams.values())))


def filter_splitpoly(f,k,r,a,n):
    out=defaultdict(int)
    for word,c in f.items():
        start=n*r
        for subword,v in filter_gram(word[start:start+k*r],k,r,a).items():
            out[word[:start]+subword+word[start+k*r:]] += c*v
    return {w:c for w,c in out.items() if c}


def minor(f,b,n,r):
    """det_{0<=i,j<b} sum_l d/dx_{li} d/dy_{lj}."""
    out=defaultdict(int)
    for pi in permutations(range(b)):
        poly=f
        for i,j in enumerate(pi):
            nxt=defaultdict(int)
            for word,c in poly.items():
                for l in range(n):
                    u,v=l*r+i,(l+n)*r+j
                    if word[u] and word[v]:
                        w=list(word)
                        w[u]-=1
                        w[v]-=1
                        nxt[tuple(w)] += c*word[u]*word[v]
            poly=nxt
        s=(-1)**sum(i>j for a,i in enumerate(pi) for j in pi[a+1:])
        for word,c in poly.items():
            out[word] += s*c
    return {w:c for w,c in out.items() if c}


def basis_poly(r):
    # Multiply product_i (X_{i,i}+X_{i+r,i})(Y_{i,i}-Y_{i+r,i}).
    n=2*r
    ans={}
    for choices in product((0,1),repeat=2*r):
        w=[0]*(2*r*n)
        for u,bit in enumerate(choices):
            side,i=divmod(u,r)
            w[(side*n+bit*r+i)*r+i]+=1
        ans[tuple(w)]=(-1)**sum(choices[r:])
    return ans


def check_rank():
    r,n=3,6
    g0=basis_poly(r)
    f=defaultdict(int)
    # One extra copy of the first annihilating linear form.
    for w,c in g0.items():
        for a,sgn in ((0,1),(r,-1)):
            t=list(w)
            t[(n+a)*r]+=1
            f[tuple(t)] += sgn*c
    assert not minor(f,1,n,r)
    assert not minor(f,2,n,r)
    g = filter_splitpoly(f,2,r,1,n)
    assert minor(g,1,n,r)
    assert not minor(g,2,n,r)
    # Transfer a common donor direction, i.e. another rank-one deformation.
    h = transfer(g,[((n+3)*r+j,(n+i)*r+j) for i in (0,1) for j in range(r)])
    assert minor(h,2,n,r)
    assert not minor(h,3,n,r)
    print('nonzero terms before, filtered, transferred', *(len(p) for p in (f,g,h)))
    print('tested principal minors of orders 1,2,3',
          [[len(minor(p,b,n,r)) for b in (1,2,3)] for p in (f,g,h)])


if __name__=='__main__':
    check_gram()
    check_rank()
