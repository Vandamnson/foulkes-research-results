"""Recovery at a shared coefficient. The site data here are synthetic."""
from random import Random
from itertools import combinations
from bounds import bounds, ceil_div

assert __debug__


def allocation(sites, C, beta, n):
    # All ways to assign the D letters to ANY number of output sites,
    # allowing every nonempty subset that leaves a marker of size <= H.
    # For each coverage and count retain the greatest total deficiency
    # and the number of ways it is attained. There is no parity restriction.
    indices = {x:i for i,x in enumerate(sorted(C))}
    table = {(0,0):(0,1)}
    for h,X in sites:
        minimum = len(X)-h
        assert minimum >= 1
        usable = sorted(indices[x] for x in X & C)
        if len(usable) < minimum:
            continue
        options = [(sum(1 << x for x in I), len(I)-minimum)
                   for r in range(minimum,len(usable)+1)
                   for I in combinations(usable,r)]
        other = table.copy()
        for (used, num), (deficit,count) in table.items():
            for bits, cost in options:
                if used & bits:
                    continue
                key = (used|bits, num+1)
                value = deficit+cost
                old,c = other.get(key, (-1,0))
                if value > old:
                    other[key] = (value,count)
                elif value == old:
                    other[key] = (value,count+c)
        table = other
    final = {k:v for (m,k),v in table.items() if m == (1 << len(C))-1}
    assert max(b for b,c in final.values()) == beta
    assert [(k,c) for k,(b,c) in final.items() if b == beta and k <= n] == [(n,1)]
    return len(final)>1, sum(c for b,c in final.values())>1


def independent(vertices, edges):
    graph = {x:set() for x in vertices}
    for x,y in edges:
        if x in vertices and y in vertices:
            graph[x].add(y)
            graph[y].add(x)
    live = vertices.copy()
    keep = set()
    while live:
        v = min(live,key=lambda x:(len(graph[x] & live), x))
        live -= graph[v] | {v}
        keep.add(v)
    return keep


def trial(rng, B, dense):
    H = rng.randint(1,B//2)
    a = 2*B+22
    V = set(range(a))
    j = rng.randint(2, a if dense else min(a,7))
    b = [0]*j
    for _ in range(rng.randint(0,B)):
        k = rng.randrange(j)
        if b[k] < H:
            b[k] += 1
    beta = sum(b)
    t = sum(x>0 for x in b)
    gamma = sum(x//2 for x in b)
    w = rng.randint(0,a-j) if not dense else a-j
    n0 = max(4,t,ceil_div(B-w-beta+t,2))
    p = j-n0-((j-n0-1)%2) if j>n0 else 0
    n = j-p
    D = 2*(n+gamma)
    bounds(a,B,H,j,t,beta,gamma,w,t,2+2*(max(b)//2))
    b = sorted(b, reverse=True)[:n]
    assert sum(b) == beta
    missing = b + [0]*(a-n)
    for _ in range(B-beta):
        k = rng.randrange(a)
        while missing[k] == H:
            k = rng.randrange(a)
        missing[k] += 1
    marker = [set(rng.sample(range(a),missing[i]-b[i])) for i in range(n)]
    # a-j active sites followed by p singly tagged ones.
    L = []
    tags = rng.sample(range(a),p)
    allowed = V-set().union(*marker)
    edges = []
    for i in range(n,a):
        omit = missing[i]
        degree = omit+1
        if i < n+w:
            degree += 1 if dense else rng.randint(1,4)
        if i >= a-p:
            x = tags[i-a+p]
            word = rng.sample(sorted(V-{x}),omit)+[x]
        else:
            word = rng.sample(range(a),degree)
        allowed.difference_update(word[:omit])
        if degree-omit >= 2:
            edges.append(word[omit:omit+2])
        L.append((omit,set(word)))
    assert len(allowed) >= a-B+beta
    safe = independent(allowed,edges)
    assert len(safe) >= 2*(n-t)
    parts = []
    for h in b[::-1]:
        count = 2+2*(h//2)
        pool = allowed if h else safe
        part = set(rng.sample(sorted(pool),count))
        parts.append(part)
        allowed -= part
        safe -= part
    parts.reverse()
    C = set().union(*parts)
    assert len(C) == D
    new = [(missing[i],marker[i] | parts[i]) for i in range(n)]
    assert not any(s in L for s in new)
    assert all(x != y for x,y in combinations(new,2))
    if D <= 12:
        alt_counts, alt_alloc = allocation(new+L,C,beta,n)
        return int(p>0), 1, alt_counts, alt_alloc
    return int(p>0),0,0,0


if __name__ == "__main__":
    rng = Random(231049)
    rows = [trial(rng,B,i%2) for B in range(2,17) for i in range(100)]
    print("tuples, split, exhaustive allocations, competing counts, alternative allocations")
    print(len(rows), *map(sum,zip(*rows)))
