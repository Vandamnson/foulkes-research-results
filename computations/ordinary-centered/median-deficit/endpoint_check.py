"""Direct endpoint dimension checks at q=a using two affine letters.

The orbit basis uses averages over permutations, including repetitions.
All ranks are exact over the rationals by primitive integer elimination.
"""
from collections import Counter
from math import gcd
from functools import lru_cache


@lru_cache(None)
def pairs(n,u,v,cap,last=(0,0)):
    if n==0:
        return ((),) if u==v==0 else ()
    if u+v>n*cap:
        return ()
    out = []
    for i in range(last[0],min(cap,u)+1):
        for j in range(last[1] if i==last[0] else 0,min(cap-i,v)+1):
            for rest in pairs(n-1,u-i,v-j,cap,(i,j)):
                out.append(((i,j),)+rest)
    return tuple(out)


def bump(p,z,dx,dy):
    i,j = p[z]
    return tuple(sorted(p[:z]+p[z+1:]+((i+dx,j+dy),)))


def equations(p,highest):
    # Scalar translation, transverse translation, then the highest equation.
    col = Counter()
    for z,(i,j) in enumerate(p):
        if i:
            col[0,bump(p,z,-1,0)] += i
        if j:
            col[1,bump(p,z,0,-1)] += j
            if highest:
                col[2,bump(p,z,1,-1)] += j
    return col


@lru_cache(None)
def powers(p,r,s):
    if not r+s:
        return {p:1}
    out = Counter()
    for j in range(len(p)):
        dx,dy = (1,0) if r else (0,1)
        out.update(powers(bump(p,j,dx,dy),r-dx,s-dy))
    return out


def restriction(p,cap):
    # On translation invariants the centered restriction sets the last
    # pair equal to the others' mean. Clear the common factor n*a^cap.
    a = len(p)-1
    col = Counter()
    for z,(i,j) in enumerate(p):
        scale = a**(cap-i-j)
        for w,c in powers(p[:z]+p[z+1:],i,j).items():
            col[3,w] += scale*c
    return col


def rank(cols):
    # Sparse row elimination, primitive integer rows. Only rows
    # containing each pivot column need to be changed.
    rows = {}
    for j,f in enumerate(cols):
        for k,c in f.items():
            rows.setdefault(k,{})[j] = c
    import heapq
    active = list(rows.values())
    used = [False]*len(active)
    support = {}
    for i,row in enumerate(active):
        for j in row:
            support.setdefault(j,set()).add(i)
    heap = [(len(row),i) for i,row in enumerate(active)]
    heapq.heapify(heap)
    total = 0
    while heap:
        size,i = heapq.heappop(heap)
        f = active[i]
        if used[i] or not f or size!=len(f):
            continue
        used[i] = True
        total += 1
        j = min(f,key=lambda j:len(support[j]))
        for k in f:
            support[k].remove(i)
        for h in list(support[j]):
            r = active[h]
            a,b = f[j],r[j]
            if len(f)==1:
                del r[j]
                support[j].remove(h)
            else:
                new = {k:a*r.get(k,0)-b*f.get(k,0) for k in r.keys()|f.keys()}
                g = gcd(*new.values())
                new = {k:v//g for k,v in new.items() if v}
                for k in r.keys()-new.keys():
                    support[k].remove(h)
                for k in new.keys()-r.keys():
                    support[k].add(h)
                active[h] = new
            if active[h]:
                heapq.heappush(heap,(len(active[h]),h))
    return total


def dim(n,u,v,cap,highest=True):
    pp = pairs(n,u,v,cap)
    return len(pp)-rank(equations(p,highest) for p in pp)


def test(a,K):
    n = a+1
    B,q = a+1+K,a
    assert n*(a-1)>=2*B+q
    un = dim(a,B,q,B+q)
    f0,f1 = (dim(n,B,q,c) for c in (a-1,a))
    pp = pairs(n,B,q,a-1)
    # Defect = dim U_a - rank(restriction on the joint kernel).
    rank_both = rank(equations(p,True)+restriction(p,a-1) for p in pp)
    defect = un-(rank_both-(len(pp)-f0))
    assert 0<=defect<=un
    Z = sum(len(pairs(a-2,u,q,K+q)) for u in range(K+1))
    assert defect<=(K+2)*Z
    Y = dim(a,K+1,q,a-1,False)
    assert f1-f0>=Y>=0
    print(a,B,q,un,defect,(K+2)*Z,f1-f0,Y)


if __name__=="__main__":
    print("a B q dim_U actual_defect upper_bound increment lower_bound")
    for a,K in ((4,0),(5,0),(5,1),(6,0),(6,1)):
        test(a,K)
