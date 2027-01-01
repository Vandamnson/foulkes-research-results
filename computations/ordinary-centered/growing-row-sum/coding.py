"""Explicitly encode and decode orbits in Coding.md.
Zero labels are implicit unless assigned a positive exponent.
"""
from bisect import bisect_right
from collections import Counter
from math import comb
from growing_arithmetic import parameters


def rank(alpha, D, size):
    # Rank D balls among size bars in colex order. Last bin is slack.
    slots = [j for j,a in enumerate(alpha) for _ in range(a)]
    slots += [size]*(D-len(slots))
    return sum(comb(j+i,i+1) for i,j in enumerate(slots))


def unrank(code,D,size):
    slots = [0]*(size+1)
    hi = size+D
    for k in range(D,0,-1):
        lo = k-1
        while hi-lo>1:
            mid = (lo+hi)//2
            if comb(mid,k) <= code:
                lo = mid
            else:
                hi = mid
        slots[lo-k+1] += 1
        code -= comb(lo,k)
        hi = lo
    assert not code
    return slots[:-1]


def reserved(R,L,M):
    return [R]+[R+(1<<j) for j in range(L)]+list(range(2*R,2*R+M))


def encode(D,q,u,pairs):
    R,L,M,H = parameters(D,q)
    assert all(a+b for a,b in pairs) and sum(b for a,b in pairs)<=q
    assert 2*u+sum(a for a,b in pairs)<=D-1
    marked = sorted((b+R*(a>0),a,b) for a,b in pairs if a or b>=R)
    special = reserved(R,L,M)
    assert special==sorted(set(special))
    data = Counter()
    original = {}

    def give(t,pair=(0,0)):
        assert t>0 and original.setdefault(t,pair)==pair
        data[t] += 1

    for a,b in pairs:
        if not a and b<R:
            give(b,(a,b))
    h = 0
    for key,a,b in marked:
        t = key+2*h+(a>0)
        for j in special:
            if j>t:
                break
            t += 1
        give(t,(a,b))
        h += (a>0)
    code = (D+1)*rank([a for key,a,b in marked],D,R+D)+u
    assert code.bit_length()<=M
    for j in range(M):
        if (code>>j)&1:
            give(2*R+j)
    d,r = divmod(H-sum(x*n for x,n in data.items()),R)
    assert d>L
    for j in range(L):
        if (r>>j)&1:
            give(R+(1<<j))
            d -= 1
    assert R not in data
    data[R] = d
    assert sum(data.values())<=H
    assert sum(x*n for x,n in data.items())==H
    return data

def decode(D,q,result):
    R,L,M,H = parameters(D,q)
    data = result.copy()
    code = sum(data.pop(2*R+j,0)<<j for j in range(M))
    idx,u = divmod(code,D+1)
    alpha = unrank(idx,D,R+D)
    data.pop(R)
    for j in range(L):
        data.pop(R+(1<<j),None)
    extra = reserved(R,L,M)
    pairs = []
    t = h = 0
    for x in sorted(data.elements()):
        if x<R:
            pairs.append((0,x))
            continue
        a = alpha[t]
        key = x-bisect_right(extra,x)-2*h-(a>0)
        pairs.append((a,key-R*(a>0)))
        t += 1
        h += (a>0)
    assert not any(alpha[t:])
    return u, sorted(pairs)


def multisets(v,r,start=(0,1)):
    if not v+r:
        yield ()
    for a in range(start[0],v+1):
        for b in range(start[1] if a==start[0] else 0,r+1):
            for tail in multisets(v-a,r-b,(a,b)):
                yield ((a,b),)+tail


def check(D,q):
    tested = set()
    for u in range((D-1)//2+1):
        for v in range(D-2*u):
            for r in range(q+1):
                for pairs in multisets(v,r):
                    y = encode(D,q,u,pairs)
                    assert decode(D,q,y) == (u,list(pairs))
                    key = tuple(sorted(y.items()))
                    assert key not in tested
                    tested.add(key)
    print("D q H distinct", D, q, parameters(D,q)[-1], len(tested))


if __name__ == '__main__':
    assert __debug__
    for D in range(2,6):
        for q in range(2*D,2*D+3):
            check(D,q)
    many = 0
    for D in (2,3,5,10,32,64,128):
        for q in sorted({2*D,2*D+1,D**2,(2*D)**2+1,10000,65536}):
            R = parameters(D,q)[0]
            h = min(D-1,q//R)
            for pairs in ([], [(D-1,q)], [(0,1)]*q, [(1,0)]*(D-1),
                          [(0,R)]*(q//R)+[(1,0)]*(D-1),
                          [(1,0)]*h+[(0,R)]*h, [(0,R-1),(0,1),(1,q-R)]):
                u = (D-1-sum(a for a,b in pairs))//2
                y = encode(D,q,u,pairs)
                assert decode(D,q,y) == (u,sorted(pairs))
                many += 1
    print("boundary and larger input tests", many)
