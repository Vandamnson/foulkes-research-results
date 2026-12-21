"""Product-group recurrence by individual permutations, before division."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import factorial, prod

assert __debug__


def mul(p, q):
    return tuple(p[i] for i in q)


def blockweight(a, b):
    # Depend on both class labels, with different coefficients in the two factors.
    return (-1)**(sum(a)+len(b))*(1+sum(a)*len(b)+2*len(a)+sum(b)**2)


def centralizer(parts):
    return prod(j**m*factorial(m) for j,m in Counter(parts).items())


def embed(n, items, perm):
    p = list(range(n))
    for i, v in zip(items, perm):
        p[i] = v
    return tuple(p)


def derangements(labels):
    for perm in permutations(labels):
        if any(x == y for x,y in zip(labels,perm)):
            continue
        f = dict(zip(labels,perm))
        result = []
        while f:
            x = next(iter(f))
            j = 0
            while x in f:
                j += 1
                x = f.pop(x)
            result.append(j)
        yield perm, tuple(sorted(result))


def pieces(n, base=2):
    yield ()
    for j in range(base,n+1):
        for rest in pieces(n-j,j):
            yield (j,)+rest


def cycles(seq, shape):
    out = []
    for j in shape:
        seg, seq = seq[:j], seq[j:]
        out.extend(seg[1:]+seg[:1])
    return tuple(out)


def check(u, v):
    A = tuple(range(1,u+1))
    B = tuple(range(u+1,u+v+1))
    n = 1+u+v
    counts = Counter()

    @cache
    def F(U,V):
        if not U and not V:
            return Counter({tuple(range(n)): 1})
        out = (F(U[1:],V) if U else F(U,V[1:])).copy()
        for i in (range(2,len(U)+1) if U else (0,)):
            for j in range(0 if U else 2,len(V)+1):
                for I in combinations(U,i):
                    if U and I[0] != U[0]:
                        continue
                    for J in combinations(V,j):
                        if not U and J[0] != V[0]:
                            continue
                        rest = F(tuple(x for x in U if x not in I),tuple(x for x in V if x not in J))
                        for (p,a),(q,b) in product(derangements(I), derangements(J)):
                            weight = blockweight(a,b)*centralizer(a)*centralizer(b)
                            f = embed(n,I+J,p+q)
                            for t,w in rest.items():
                                out[mul(f,t)] += weight*w
        return out

    @cache
    def marked(p, q):
        out = Counter()
        for I in permutations(A,len(p)-1):
            for J in permutations(B,len(q)):
                U = (0,)+I
                perm = embed(n,U+J,tuple(U[j] for j in p)+tuple(J[j] for j in q))
                for t,w in F(tuple(x for x in A if x not in I), tuple(x for x in B if x not in J)).items():
                    out[mul(perm,t)] += w
        return out

    def M(h,s,r):
        return marked(cycles(tuple(range(1+h+sum(s))), (1+h,)+s),
                      cycles(tuple(range(sum(r))),r))

    for h in range(u):
        for s,r in product(pieces(u-h-1),pieces(v)):
            left = Counter()
            for i in A:
                swap = embed(n,(0,i),(i,0))
                for t,w in M(h,s,r).items():
                    left[mul(swap,t)] += w
            right = M(h+1,s,r).copy()
            counts["equations"] += 1
            k = 1+h+sum(s)
            p = cycles(tuple(range(k)),(h+1,)+s)
            q = cycles(tuple(range(sum(r))),r)
            for i in range(1,k):
                right.update(marked(mul(embed(k,(0,i),(i,0)),p),q))
                counts["collisions"] += 1
            for a,b in product(pieces(u-h-sum(s)),pieces(v-sum(r))):
                for i,l in enumerate(a):
                    counts["attachments"] += 1
                    counts["mixed"] += bool(b)
                    rp = M(h+l,tuple(sorted(s+a[:i]+a[i+1:])),tuple(sorted(r+b)))
                    mult = l*blockweight(a,b)
                    for t,w in rp.items():
                        right[t] += mult*w
            assert left == right, (u,v,h,s,r)
            counts["entries"] += len(left.keys()|right.keys())
    return counts


if __name__ == "__main__":
    total = Counter()
    for i,j in product(range(1,6),range(2,6)):
        if i+j <= 8:
            total.update(check(i,j))
    print("equations, collisions, attachments, mixed, group coefficients",
          *(total[key] for key in ("equations","collisions","attachments","mixed","entries")))
    assert min(total.values()) > 0
