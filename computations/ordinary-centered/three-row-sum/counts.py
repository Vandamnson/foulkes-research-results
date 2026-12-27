"""Scalar factors, label budgets and lift margins. No representation software."""
from collections import Counter
from itertools import product
from math import comb
from routing import label

assert __debug__


def times(p, q):
    out = Counter()
    for u, a in p.items():
        for v, b in q.items():
            out[tuple(x+y for x,y in zip(u,v))] += a*b
    return {u: a for u, a in out.items() if a}


def primitive(q, e):
    one = {(0,)*q: 1}
    if q == 3 and e == 6:
        f = one
        for a in range(q):
            p = {tuple(int(j==i) for j in range(q)): u
                 for i, u in ((a,1),((a+1)%q,-1))}
            f = times(f,times(p,p))
    else:
        f = Counter()
        for i in range(q):
            p = {tuple(int(j==k) for j in range(q)): q*(k==i)-1
                 for k in range(q)}
            term = one
            for _ in range(e):
                term = times(term, p)
            f.update(term)
    # Convert a symmetric polynomial to positive brackets by lifting
    # z^a to [X^(a+1)]/(a+1). Multiply all by a common denominator.
    bracket = Counter()
    for v, a in f.items():
        b = tuple(sorted(u+1 for u in v))
        n = a*(720**q)
        for u in b:
            n, r = divmod(n,u)
            assert not r
        bracket[b] += n
    derivative = Counter()
    for b, n in bracket.items():
        for i, u in enumerate(b):
            if u>1:
                t = tuple(sorted(b[:i]+(u-1,)+b[i+1:]))
                derivative[t] += n*u
    assert not any(derivative.values())
    assert any(c for b,c in bracket.items() if min(b)>1)
    return max(max(b) for b,c in bracket.items() if c)


def decompose(q, e):
    assert q >= 2 and e in (q,q+2,2*q)
    parts = [3] if q%2 else []
    parts.extend([2]*((q-sum(parts))//2))
    if e == 2*q:
        return [(u,2*u) for u in parts]
    return [(u,u+(e-q if i==0 else 0)) for i,u in enumerate(parts)]


def grid(caps):
    z = Counter()
    for c,p,v,g in product((*range(12),31,100),(*range(10),20,37),
                           (1,2,3,4,7,11,50,318), (1,2,3,7,20,67,349)):
        j = v+p+2*c+5
        i = j+g
        table = set()
        for x in range(min(p,g)+1):
            for k in range(c+1):
                t,s = label(p,x,k)
                assert (t,s) not in table and 1 <= s <= g
                table.add((t,s))
                l = j-t
                assert l >= v+p+3 and l >= v+4 and t>=1
                if v+p-x-k < 2:
                    continue
                q,e = k+s,x+t
                if q == 1:
                    assert e in (1,3)
                    cap = v+p-x+e
                else:
                    parts = decompose(q,e)
                    assert sum(a for a,b in parts)==q and sum(b for a,b in parts)==e
                    cap = max([v+p-x]+[caps[b] for b in parts])
                assert cap < l
                z['allowed label triples'] += 1
                z['at cap'] += cap == l-1
        for w in {v, (v+j)//2, j-1, j, j+p, i, (i+j+p)//2}:
            m = i+j+p-w
            if m < max(w,i):
                continue
            d = i+j+p+(j-3)*v
            assert d+m <= (i-1)*(j-1)+1
            for t in set(a for a,b in table):
                l = j-t
                assert d-j+m <= (i-1)*(l-1)+1
                assert d-j+w <= (i-2)*(l-1)+2
                z['lift margin pairs'] += 1
    return z


if __name__=='__main__':
    caps = {(q,e):primitive(q,e) for q in [2,3] for e in sorted({q,q+2,2*q})}
    print('primitive caps',caps)
    print(dict(sorted(grid(caps).items())))
    for a in range(17,2002,2):
        v,m = (a-1)//2,2*a-4
        if v%2: continue
        assert m+2*v == 3*a-5
        assert m-(a-1)>=v and m-(a-1)<=a-2
        assert 2*m+(a-2)*v <= a*(a-1)
    print('checked strict family at a = 17,21,...,2001')
