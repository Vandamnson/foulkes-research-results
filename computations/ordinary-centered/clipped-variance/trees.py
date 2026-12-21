"""Exact checks of tree weights, alternant dimensions and the separated row estimate."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random


def connected(n, edges):
    parts = [{i} for i in range(n)]
    for i, j in edges:
        if parts[i] is parts[j]:
            return False
        joined = parts[i] | parts[j]
        for x in joined:
            parts[x] = joined
    return True


graphs = count = 0
for n in range(2, 9):
    for p in range(1, n//2+1):
        edges = list(product(range(p), range(p, n)))
        usage = Counter()
        num = 0
        for tree in combinations(edges, n-1):
            if connected(n, tree):
                num += 1
                usage.update(tree)
        assert num == p**(n-p-1)*(n-p)**(p-1)
        assert all(usage[e]*len(edges) == num*(n-1) for e in edges)
        graphs += 1
        count += num
print("Complete bipartite graphs and enumerated spanning trees:", graphs, count)


def delta(a):
    return prod(x-y for x, y in combinations(a, 2))


def stair(m):
    return delta(range(m, 0, -1))


def dim(a):
    return F(delta(a), stair(len(a)))


rng = Random(21733)
terms = collapsed = 0
for n in [12, 23, 31, 50, 71]:
    width = 32
    for gap in [0, 10**6, 10**30]:
        for q in range(1, n//2+1):
            m = n-q
            for trial in range(10):
                # Clusters of strict size < n/10, separated by > width.
                group = rng.randint(1, (n-1)//10)
                rows = [((n-1-i)//group)*3*width for i in range(n)]
                rows[0] += gap
                assert all(sum(x <= y <= x+width for y in rows)*10 < n for x in rows)
                a = [v+n-1-i for i, v in enumerate(rows)]
                selected = set(rng.sample(range(n), q)) if trial else set(range(q))
                left = [x for i, x in enumerate(a) if i in selected]
                right = [x for i, x in enumerate(a) if i not in selected]
                cross = prod(abs(x-y) for x, y in product(left, right))
                ratio = F(stair(n), stair(q)*stair(m))
                assert dim(left)*dim(right)*cross == dim(a)*ratio
                assert ratio <= n**(q*m)
                l0 = rows[0]-rows[-1]+1
                l1 = right[0]-right[-1]-m+2
                if l0 > 8*l1:
                    collapsed += 1
                assert cross**5*(8*l1)**(5*m) >= (width//2)**(4*q*m)*l0**(5*m)
                terms += 1
print("Alternant splits and cases with width ratio above eight:", terms, collapsed)
assert 2*4-24*F(4, 5)+(2*4+1) == -F(11, 5)
print("Net exponent per larger-group index at q = 1:", -F(11, 5))
