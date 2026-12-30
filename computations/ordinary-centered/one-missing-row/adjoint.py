"""Evaluate the two sides of the adjoint identity independently, over the integers."""
from collections import defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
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



def raised(C,q,a,b):
    # The nonstandard ordering [i,*] contributes a global sign (-1)^sum(a).
    D=sum(a)+sum(b)
    assert len(C)+D<=q
    cols=[(0,1)+tuple(i+2 for i in c) for c in C] + [(0,1)]*(q-D-len(C))
    for i,r in enumerate(a):
        cols += [(1,i+2)]*r
    for i,r in enumerate(b):
        cols += [(0,i+2)]*r
    return highest(len(a)+2,cols)

def testpoly(Q,q,a,b):
    # Disjoint marks on the final letters, first set at 1 only, second at 0 only.
    first=q-sum(a)-sum(b)
    marks=[0]*len(a)
    large=[(1<<q)-1]*2
    for t,counts in enumerate((a,b)):
        for i,c in enumerate(counts):
            for _ in range(c):
                marks[i]|=1<<first
                large[t]^=1<<first
                first+=1
    assert first==q
    return {tuple(large)+tuple(x|y for x,y in zip(W,marks)):v for W,v in Q.items()}

def run(q,coeff,alpha,beta):
    j=len(alpha)
    n=j+2
    gam=tuple(sum(len(c)>i for c in coeff) for i in range(max(len(c) for c in coeff)))
    shape=(q,q)+gam
    deg=[sum(i in c for c in coeff) for i in range(j)]
    wanted=(q-sum(alpha),q-sum(beta))+tuple(d+a+b for d,a,b in zip(deg,alpha,beta))
    R=raised(coeff,q,alpha,beta)
    Q=testpoly(odd_marker(highest(j,coeff),j),q,alpha,beta)
    tests=nonzero=outside=0
    ratio=None
    for C,v in columns(shape,n,q):
        if v!=wanted:
            continue
        P=highest(n,C)
        adjoint=dot(P,R,factorial=True)
        literal=dot(odd_marker(P,n),Q)
        if adjoint:
            assert literal
            if ratio is None:
                ratio=Fraction(literal,adjoint)
            assert literal==ratio*adjoint,(C,ratio,literal,adjoint)
            nonzero+=1
            outside+=int(P!=R)
        else:
            assert not literal
        tests+=1
    assert ratio
    print(q,j,shape,wanted,tests,nonzero,outside,ratio,flush=True)
    place_y.cache_clear()
if __name__=='__main__':
    print('q J shape profile tests nonzero nonidentical_nonzero ratio')
    for args in [
            (3,((0,),),(1,0),(0,1)),(3,((0,1),),(1,0),(0,1)),
            (4,((0,),(1,)),(1,0),(1,0)),(4,((0,1),(0,)),(1,0),(0,1)),
            (4,((0,),),(1,1),(1,0)),(4,((0,1),),(1,1),(1,0)),
            (4,((0,1),),(0,1,1),(1,0,0)),(4,((0,1),(2,)),(1,0,0),(0,1,0)),
            (5,((0,1),),(2,1),(1,0)),(5,((0,),(1,)),(1,1),(1,0)),
            (5,((0,1),(0,1)),(1,1),(1,0))]:
        run(*args)
