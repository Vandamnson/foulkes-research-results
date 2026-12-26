"""Exact small chamber vertices, vertical strips and parity support values."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm


def vertex(k, equations):
    a = [[Q(z) for z in r] for r in equations]
    for j in range(k):
        i = next((i for i in range(j,k) if a[i][j]), None)
        if i is None:
            return
        a[i], a[j] = a[j], a[i]
        a[j] = [c/a[j][j] for c in a[j]]
        for i in range(k):
            if i != j and a[i][j]:
                a[i] = [c-a[i][j]*d for c, d in zip(a[i], a[j])]
    return tuple(r[-1] for r in a)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def check(k, parity):
    cube = list(product((0,1), repeat=k))
    allowed = [v for v in cube if sum(v)%2 == parity]
    # lhs >= rhs. Order and endpoint inequalities imply every box constraint.
    rows = [tuple(2*x-1 for x in v)+(1-(k-sum(v)),)
            for v in cube if (k-sum(v))%2 != parity]
    rows += [(-1,)+(0,)*(k-1)+(-1,), (0,)*(k-1)+(1,0)]
    for j in range(k-1):
        rows.append(tuple(int(i==j)-int(i==j+1) for i in range(k))+(0,))
    vertices = set()
    for eqs in combinations(rows, k):
        z = vertex(k, eqs)
        if z is not None and all(dot(r,z)>=r[-1] for r in rows):
            vertices.add(z)
    if not allowed:
        assert not vertices
        return
    assert vertices
    targets = {}
    for v in vertices:
        n = lcm(*(x.denominator for x in v))
        targets[v] = n
    reach = {(0,)*k}
    for n in range(1, 2*max(targets.values())+1):
        nxt = set()
        for rho in reach:
            for inc in allowed:
                nu = tuple(sorted((x+y for x,y in zip(rho,inc)),reverse=True))
                assert all(0 <= y-x <= 1 for x,y in zip(rho,nu))
                assert sum(nu)-sum(rho) == sum(inc)
                nxt.add(nu)
        reach = nxt
        for v in list(targets):
            if tuple(n*x for x in v) in reach:
                del targets[v]
        if not targets:
            break
    assert not targets
    print("dimension", k, "parity", parity, "vertices", len(vertices),
          "all realized through", n, "sites")


if __name__ == "__main__":
    for k in range(1,5):
        for parity in range(2):
            check(k,parity)
    total = 0
    for k in range(1,7):
        for z in product(range(-2,3),repeat=k):
            best = sum(max(x,0) for x in z)
            fav = sum(x>0 for x in z)%2
            # Direct dynamic maxima in each parity.
            prev = [0,-100]
            for x in z:
                prev = [max(prev[i],prev[1-i]+x) for i in (0,1)]
            assert prev[fav]==best and prev[1-fav]==best-min(map(abs,z))
            total += 2
    print("integer support values checked", total)
