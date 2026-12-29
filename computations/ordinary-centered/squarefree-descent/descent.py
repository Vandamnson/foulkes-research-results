"""Exact ranks for simultaneous squarefree row extraction on bracket products.

Use standard monomials in the source and expand all row coordinates over Z.
Keep the first through the last row squarefree in succession.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations


def standard(r, k, d):
    # Place each successive label as a horizontal strip.
    def add(t, rows):
        if t == len(d):
            assert all(len(x)==k for x in rows)
            yield tuple(zip(*rows))
            return

        def layer(i, n, new):
            if i == r:
                if n == 0:
                    yield from add(t+1, tuple(new))
                return
            mx = min(len(rows[i])+n,k if not i else len(rows[i-1]))
            lo = k if i < r-(len(d)-t-1) else len(rows[i])
            for l in range(lo, mx+1):
                yield from layer(i+1,n-l+len(rows[i]),
                                 new+[rows[i]+(t,)*(l-len(rows[i]))])
        yield from layer(0,d[t],[])
    yield from add(0,((),)*r)


def sign(p):
    return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])


def restrict(r, word, depth):
    # Keys are tuples of sorted row label lists. The first depth rows
    # are squarefree. Repeated coordinates elsewhere are ordinary powers.
    values = {((),)*r:1}
    for col in word:
        terms = [(p,sign(p)) for p in permutations(col)]
        nxt = Counter()
        for entries, c in values.items():
            for p, s in terms:
                if any(p[j] in entries[j] for j in range(depth)):
                    continue
                key = tuple(tuple(sorted(u+(i,))) for u,i in zip(entries,p))
                nxt[key] += c*s
        values = {i:c for i,c in nxt.items() if c}
    return values


def add(v, scale, w):
    for k,x in w.items():
        y = v.get(k,0)+x*scale
        if y:
            v[k] = y
        elif k in v:
            del v[k]


def rank(r, words, depth):
    bases = {}
    for word in words:
        v = restrict(r,word,depth)
        while v:
            t = min(v)
            if t not in bases:
                bases[t] = {k:Fraction(x,v[t]) for k,x in v.items()}
                break
            add(v, -v[t], bases[t])
    return len(bases)


def check(r,d):
    k,rem = divmod(sum(d),r)
    assert not rem
    words = list(standard(r,k,d))
    ranks = [rank(r,words,t) for t in range(1,r+1)]
    assert len(words) >= ranks[0]
    assert ranks == sorted(ranks,reverse=True)
    if k%2 and len(d)==k:
        assert all(x==0 for x in ranks[1:])
    print("r",r,"k",k,"degrees",d,"dimension",len(words),
          "ranks",ranks, "first kernel",len(words)-ranks[0],flush=True)
    return len(words), ranks


if __name__ == "__main__":
    assert check(2,(2,)*3)==(1,[0,0])
    assert check(2,(2,)*4)==(3,[1,1])
    assert check(2,(2,)*5)==(6,[0,0])
    assert check(2,(1,)*8)[0]==14
    check(2,(3,3,1,1,1,1))
    check(2,(3,2,2,1,1,1))
    check(2,(2,2,2,1,1))
    check(2,(2,2,2,2,1,1))
    check(3,(3,)*3)
    check(3,(3,)*4)
    check(3,(4,3,2,2,1))
    check(3,(3,3,2,2,2))
    check(3,(3,3,3,1,1,1))
    assert check(3,(3,)*5) == (6,[6,0,0])
    assert check(3,(3,)*6) == (40,[15,1,1])
    assert check(3,(4,3,3,3,2,2,1)) == (62,[54,6,0])
    check(4,(4,)*4)
    check(4,(4,4,4,3,1))
