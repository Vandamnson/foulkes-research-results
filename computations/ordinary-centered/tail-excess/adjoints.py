"""Evaluate the two sides of the adjoint identity independently, over the integers."""
from collections import defaultdict
from functools import cache
from itertools import combinations, permutations
from math import factorial as fac, prod
from fractions import Fraction


def parity(order):
    return (-1)**sum(x > y for i, x in enumerate(order) for y in order[i+1:])


def sign(a, b):
    neg = 0
    while a:
        bit = a & -a
        a -= bit
        neg += ((bit-1) & b).bit_count()
    return (-1)**neg


def add(results):
    out = defaultdict(int)
    for key, v in results:
        out[key] += v
    return {k: v for k, v in out.items() if v}


def dot(A, B, factorial=False):
    return sum(a*B.get(key, 0)*(prod(map(fac, key)) if factorial else 1)
               for key, a in A.items())


def mul(A, B):
    return add((tuple(a+b for a, b in zip(x, y)), u*v)
               for x, u in A.items() for y, v in B.items())


@cache
def minor(j, cols):
    # j by j matrix with all initial rows up to the length of cols.
    poly = {}
    for perm in permutations(cols):
        term = [0]*(j*j)
        for i, s in enumerate(perm):
            term[i*j+s] = 1
        poly[tuple(term)] = parity(perm)
    return poly


def partitions(x, length, cap):
    if x == 0:
        yield ()
    elif length:
        for i in range(min(x, cap), 0, -1):
            for p in partitions(x-i, length-1, i):
                yield (i,)+p


def columns(gam, j, c):
    heights = [sum(x >= i for x in gam) for i in range(1, gam[0]+1)]
    def rec(t, col_list, degrees):
        if t == len(heights):
            yield tuple(col_list), tuple(degrees)
            return
        for S in combinations(range(j), heights[t]):
            if t and heights[t] == heights[t-1] and S < col_list[-1]:
                continue
            if all(degrees[i] <= c for i in S):
                new = [x+int(i in S) for i, x in enumerate(degrees)]
                yield from rec(t+1, col_list+[S], new)
    yield from rec(0, [], [0]*j)


def highest(j, cols):
    u = {(0,)*(j*j): 1}
    for S in cols:
        u = mul(u, minor(j, S))
    return u


@cache
def distribute(row):
    # Exterior coproduct of e_1 ^ ... ^ e_n among the labelled sites.
    n = sum(row)
    def rec(bits, r):
        if r == len(row)-1:
            yield (bits,), 1
        else:
            for ids in combinations((i for i in range(n) if bits >> i & 1), row[r]):
                first = sum(1 << i for i in ids)
                for rest, a in rec(bits ^ first, r+1):
                    yield (first,) + rest, a*sign(first, bits ^ first)
    return tuple(rec((1 << n)-1, 0))


@cache
def place_y(n, rows):
    # Polarize each row in its own initial set of indices, then regroup by site.
    if not rows:
        return {(0,)*n: 1}
    last = rows[-n:]
    before = rows[:-n]
    cross = (-1)**sum(a*b for i, a in enumerate(before)
                      for l, b in enumerate(last) if i % n > l)
    out = defaultdict(int)
    for sites, a in place_y(n, before).items():
        for pieces, d in distribute(last):
            if any(x & y for x, y in zip(sites, pieces)):
                continue
            key = tuple(x | y for x, y in zip(sites, pieces))
            out[key] += a*d*cross*prod(sign(x, y) for x, y in zip(sites, pieces))
    return {k: a for k, a in out.items() if a}


def odd_marker(f, j):
    # The factorials restore permutations within each row-site intersection.
    return add((v, a*w*prod(map(fac, term))) for term, a in f.items()
               for v, w in place_y(j, term).items())


def shifted(j,ell,cols,alpha,beta):
    n=j+2
    u={(0,)*(n*n):1}
    for _ in range(ell-len(cols)):
        u=mul(u,minor(n,(0,1)))
    for i,(a,b) in enumerate(zip(alpha,beta),2):
        for _ in range(a):
            u=mul(u,minor(n,(1,i)))
            u={v:-z for v,z in u.items()}
        for _ in range(b):
            u=mul(u,minor(n,(0,i)))
    for c in cols:
        u=mul(u,minor(n,(0,1)+tuple(x+2 for x in c)))
    return u


@cache
def orientations(masks):
    """Each remaining letter must occur at exactly two sites, once in each upper row."""
    n=len(masks)
    full=0
    for mask in masks:
        full|=mask
    locs=[tuple(i for i,m in enumerate(masks) if m>>k&1) for k in range(full.bit_length())]
    if any(len(t)!=2 for t in locs):return {}
    terms={(0,)*n:1}
    for p,q in locs:
        tmp=defaultdict(int)
        for exps,val in terms.items():
            for src,dst in ((p,q),(q,p)):
                # Working in pure exterior columns, polarize each row in increasing order.
                m=list(exps)
                m[src]+=1
                tmp[tuple(m)]+=val*(-1)**(src>dst)
        terms=tmp
    # Restore the sign change for first sorting the 2q tensor positions by letter.
    q=len(locs)
    cross=0
    for i,(p,r) in enumerate(locs):
        for k in range(i):
            for u in locs[k]:
                cross+=int(u>p)+int(u>r)
    return {u:v*(-1)**(q*(q-1)//2+cross) for u,v in terms.items()}


def evaluate(P,j,ell,Q,alpha,beta):
    n=j+2
    total=0
    full=(1<<ell)-1
    W1=(1<<sum(alpha))-1
    W2=(1<<sum(beta))-1
    def tags(R,off):
        return tuple(((1<<r)-1)<<(off+sum(R[:i])) for i,r in enumerate(R))
    tags1=tags(alpha,ell)
    tags2=tags(beta,ell+sum(alpha))
    big=(full | (W2<<(ell+sum(alpha))),full | (W1<<ell))
    for term,a in P.items():
        x,z,y=term[:n],term[n:2*n],term[2*n:]
        cross=(-1)**sum((u+w)*v for i,(u,w) in enumerate(zip(x,z))
                          for r,v in enumerate(y) if i>r%n)
        scale=cross*a*prod(map(fac,term))
        for ysites,w in place_y(n,y).items():
            for old,d in Q.items():
                goal=big+tuple(v|a|b for v,a,b in zip(old,tags1,tags2))
                if any((v&u)!=u for v,u in zip(goal,ysites)):continue
                xz=tuple(v^u for v,u in zip(goal,ysites))
                if any(v.bit_count()!=p+r for v,p,r in zip(xz,x,z)):continue
                upper=orientations(xz).get(x,0)
                total+=scale*w*d*upper*prod(sign(v,u) for v,u in zip(xz,ysites))
    return total


def compare(j,s,total):
    tests=hits=offsite=0
    ell=s+1
    ratios={}
    for gam in partitions(total,j,ell-1):
        opts=[]
        for cols,d in columns(gam,j,s-1):
            r=tuple(s-x for x in d)
            for U in combinations([i for i,x in enumerate(r) if x],2):
                beta=tuple(int(i in U) for i in range(j))
                alpha=tuple(t-b for t,b in zip(r,beta))
                P=shifted(j,ell,cols,alpha,beta)
                Q=odd_marker(highest(j,cols),j)
                opts.append((P,Q,alpha,beta,d))
        for P,_,al,be,deg in opts:
            for adj,Q,alpha,beta,d in opts:
                literal=evaluate(P,j,ell,Q,alpha,beta)
                predicted=dot(P,adj,factorial=True)
                tests+=1
                assert bool(predicted)==bool(literal),(gam,d,alpha,beta,deg,literal,predicted)
                if not predicted:continue
                hits+=1
                offsite+=int((al,be)!=(alpha,beta))
                ratio=Fraction(literal,predicted)
                assert ratios.setdefault((gam,alpha,beta),ratio)==ratio,(gam,d,alpha,beta,deg,literal,predicted)
    print(j,s,total,len(ratios),tests,hits,offsite,flush=True)


if __name__=='__main__':
    print("j s degree cases pairings nonzero other-pattern")
    for args in ((2,2,1),(2,3,2),(2,3,3),(3,2,2),(3,3,2),(3,2,3)):
        compare(*args)
