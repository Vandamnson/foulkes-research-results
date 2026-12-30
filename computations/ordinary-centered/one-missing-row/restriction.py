"""Direct restriction of the raised monomials in Sections 8.2 and 9.2."""
from collections import defaultdict
from functools import cache
from itertools import product, combinations_with_replacement
from math import comb

prime = 1009
assert __debug__ and all(prime % i for i in range(2, 32))


@cache
def multinomial(n, k):
    if k == 1:
        return [((n,), 1)]
    return [((a,)+u, comb(n, a)*c % prime)
            for a in range(n+1)
            for u, c in multinomial(n-a, k-1)]


def eliminate(x):
    # Replace x_J by the negative sum of the other x_i.
    return [(tuple(a+b for a, b in zip(x, u)), c*(-1)**x[-1])
            for u, c in multinomial(x[-1], len(x)-1)]


def check(cols):
    pivots = {}
    for x, z in cols:
        col = {u+v: a*b % prime for u, a in eliminate(x) for v, b in eliminate(z)}
        while col:
            lead = max(col)
            if lead not in pivots:
                inv = pow(col[lead], -1, prime)
                pivots[lead] = {k: c*inv % prime for k, c in col.items()}
                break
            val = col[lead]
            for k, c in pivots[lead].items():
                rem = (col.get(k, 0)-val*c) % prime
                if rem:
                    col[k] = rem
                else:
                    col.pop(k, None)
        else:
            raise AssertionError((x, z, len(cols)))
    assert len(pivots) == len(cols)

print("J max-r multisets matrices columns largest-matrix")
for J, limit in [(3, 7), (4, 4)]:
    profiles = matrices = total = largest = 0
    for r in combinations_with_replacement(range(1, limit+1), J):
        profiles += 1
        B = sum(r)
        c = (B+1)//2+2 if J == 3 else (B+3)//4+2
        by_degree = defaultdict(list)
        for beta in product(*(range(i+1) for i in r)):
            R2 = sum(beta)
            R1 = B-R2
            if R2 > R1:
                continue
            b = 1 if R2+c > R1+1 else 2
            for p in range(J):
                if beta[p] != max(beta):
                    continue
                # Test even the separate choices at tied maximum positions.
                x = tuple(r[i]-beta[i]+b*(i == p) for i in range(J))
                z = tuple(beta[i]+c*(i == p) for i in range(J))
                if sum(x) < sum(z):
                    x, z = z, x
                by_degree[sum(x), sum(z)].append((x, z))
        for cols in by_degree.values():
            check(cols)
            matrices += 1
            total += len(cols)
            largest = max(largest, len(cols))
    print(J, limit, profiles, matrices, total, largest)
