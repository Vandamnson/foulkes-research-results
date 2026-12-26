"""An integer rank certificate for the small coefficient prescription."""
from collections import Counter
from itertools import product

# A prime divisor test suffices at this small modulus.
prime = 101
assert all(prime%i for i in range(2,11))


def powers(caps,degree,prefix=()):
    if len(prefix)==len(caps):
        if degree==0: yield prefix
        return
    for a in range(min(caps[len(prefix)],degree)+1):
        yield from powers(caps,degree-a,prefix+(a,))


def add(row,basis):
    row = {i:c%prime for i,c in row.items() if c%prime}
    while row:
        p = max(row)
        if p not in basis:
            scale = pow(row[p],-1,prime)
            basis[p] = {i:c*scale%prime for i,c in row.items()}
            return
        c = row[p]
        for i,b in basis[p].items():
            v = (row.get(i,0)-c*b)%prime
            if v: row[i]=v
            else: row.pop(i,None)


def data(s,M):
    caps = (2,)*s+(3,)*M
    def key(w): return tuple(sorted(w[:s]))+tuple(w[s:])
    def labels(deg):
        return [w for w in powers(caps,deg) if w==key(w)]
    words = labels(s+M)
    keys = {w:i for i,w in enumerate(words)}
    rows = []
    for w in labels(s+M-1):
        row = Counter()
        for i,a in enumerate(w):
            if a<caps[i]:
                word = key(w[:i]+(a+1,)+w[i+1:])
                row[keys[word]]+=a+1
        rows.append(dict(row))
    target = {}
    for i in range(M):
        def put(tag,Q,H):
            w = [1]*(s+M)
            for j,a in Q: w[j]=a
            for j,a in H: w[s+j]=a
            target[tag]=keys[key(w)]
        put(("c",i),[(0,0)],[(i,2)])
        put(("b",i),[(0,2)],[(i,0)])
        for j in range(M):
            if i!=j: put(("u",i,j),[(0,0)],[(i,3),(j,0)])
        if s>=2: put(("v",i),[(0,0),(1,0)],[(i,3)])
    if s>=2: put(("f",),[(0,0),(1,2)],[])
    assert len(set(target.values()))==len(target)
    return words,rows,target


def test(s,M):
    words,rows,target = data(s,M)
    pivots = {}
    for row in rows: add(row,pivots)
    for j in target.values(): add({j:1},pivots)
    assert len(pivots)==len(rows)+len(target)
    print(s,M,len(words),len(rows),len(target),len(pivots))


if __name__=="__main__":
    print("s M columns derivative-rows prescribed-rows combined-rank mod",prime)
    for s,M in product((1,2,3),(5,6)): test(s,M)
