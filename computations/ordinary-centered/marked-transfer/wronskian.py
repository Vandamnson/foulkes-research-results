"""Exact Wronskian equations in coefficient coordinates, independent of characters."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from spaces import rank, rational_rank

assert __debug__


def insert(L,i):
    return tuple(sorted(L+(i,)))


def wedge(n):
    # Exterior product of the n Wronskians W(f,t^j), 1 <= j <= n.
    # The second tuple records the monomial in coefficients of f.
    r = {((),()):1}
    for j in range(1,n+1):
        a = Counter()
        for (rows,p),c in r.items():
            for i in range(n+1):
                k = i+j-1
                if i!=j and k not in rows:
                    a[insert(rows,k),insert(p,i)] += c*(j-i)*(-1)**sum(x>k for x in rows)
        r = {k:v for k,v in a.items() if v}
    out = defaultdict(dict)
    for (rows,p),c in r.items():
        assert p[0]==0
        out[rows][p[1:]] = c
    return out


def functional(n,bank,rows):
    # Cofactor expansion after fixing the other n-2 coordinate columns.
    H = {}
    for k in rows:
        for p,c in bank[tuple(x for x in rows if x!=k)].items():
            H[k,p] = c*(-1)**rows.index(k)
    assert H
    for j in range(n+1):
        ans = Counter()
        for (k,p),c in H.items():
            i = k+1-j
            if 0<=i<=n:
                ans[insert(p,i)] += (j-i)*c
        assert not any(ans.values())
    return H


def equation(n,H):
    # Slot (s,i) is coefficient of z^s x^i y^(n-i-s).
    p = Counter()
    for (k,m),c in H.items():
        base = tuple((0,i) for i in m)
        for i in range(n+1):
            if i<n and 0<=k-i<n:
                p[tuple(sorted(base+((1,i),(1,k-i))))] += c
            if 0<=k-i<=n-2:
                p[tuple(sorted(base+((0,i),(2,k-i))))] -= 2*c
    return {m:c for m,c in p.items() if c}


def extract(n,p):
    # Substitute a general product of a linear form and a form of degree n-1.
    ans = Counter()
    for m,c in p.items():
        choices = []
        for s,i in m:
            moves = []
            if s: moves.append((1,0))
            if i: moves.append((0,1))
            if s+i<n: moves.append((0,0))
            choices.append(moves)
        for row in product(*choices):
            q = tuple(sorted((s-r,i-j) for (s,i),(r,j) in zip(m,row)))
            ans[tuple(map(sum,zip(*row))),q] += c
    ans = {m:c for m,c in ans.items() if c}
    assert all(w[0]==0 for w,q in ans)
    return ans


def binary(n):
    # f = product_{i=1}^n (x-i y), indexed by exponent of x.
    f = [1]
    for i in range(1,n+1):
        f = [x-i*y for x,y in zip([0]+f,f+[0])]
    return f


def first(n,p):
    # Coefficients of epsilon at f + epsilon z^2 h. There are no higher ones.
    f = binary(n)
    out = [0]*(n-1)
    for m,c in p.items():
        if m[-1][0]==2:
            assert all(s==0 for s,i in m[:-1])
            out[m[-1][1]] += c*prod(f[i] for s,i in m[:-1])
    return out


def size(n,m):
    return ((n-1)*comb(n+m-1,m-1)+comb(n+1,2)*comb(n+m-2,m-2))


def test(n):
    bank = wedge(n)
    gen = []
    nonzero = 0
    best = None
    for r in combinations(range(2*n-1),n+1):
        p = equation(n,functional(n,bank,r))
        gen.append(p)
        if extract(n,p):
            nonzero += 1
        v = first(n,p)
        if any(v) and best is None:
            best = next(x for x in v if x)
    assert best and len(gen)==comb(2*n-1,n-2)
    print("degree",n,"generators",len(gen),"nonzero full extractions",nonzero,
          "projected",0,"first derivative",best,"second derivative of square",2*best**2)
    for d in range(1,4):
        blocks = defaultdict(list)
        for p in gen:
            for q in combinations_with_replacement(range(n+1),d-1):
                col = {tuple(sorted(m+tuple((0,i) for i in q))):c for m,c in p.items()}
                weights = {sum(i for s,i in m) for m in col}
                assert len(weights)==1
                blocks[weights.pop()].append(col)
        method = rational_rank if n<=4 else rank
        actual = sum(method(cols) for cols in blocks.values())
        expected = size(n,n+d)-size(n+d,n)
        assert actual==expected
        print(" gap",d,"products",sum(map(len,blocks.values())),
              "span",actual,"ambient difference",expected,
              "over Q" if n<=4 else "mod 10009")


if __name__=='__main__':
    for n in range(2,6):
        test(n)
