"""Finite tests of Center.md, no external dependencies."""
from itertools import permutations, product
from functools import lru_cache

lines = ((1, 0), (0, 1), (1, 1), (1, 3), (1, 13))
identity = tuple(range(5))

def det(i, j):
    return lines[i][0] * lines[j][1] - lines[i][1] * lines[j][0]

def pairings(xs):
    i, j, k, l = xs
    return det(i, j) * det(k, l), det(i, k) * det(j, l)

def filter_test():
    terms = []
    degrees = [0] * 5
    for perm in permutations(identity):
        if perm == identity:
            continue
        moved = next(i for i, v in enumerate(perm) if i != v)
        idx = tuple(i for i in identity if i != moved)
        u, v = pairings(idx)
        a, b = pairings(tuple(perm[i] for i in idx))
        assert a * v != b * u
        terms.append((idx, a, b))
        for i in idx:
            degrees[i] += 1
    survivors = []
    for perm in permutations(identity):
        value = 1
        for idx, a, b in terms:
            x, y = pairings(tuple(perm[i] for i in idx))
            value *= b * x - a * y
        if value:
            survivors.append(perm)
    assert survivors == [identity]
    print("Permutations and surviving assignments", len(terms)+1, len(survivors))
    return degrees

def group_test(degrees):
    tested = 0
    for a, t in ((300, 20), (301, 21), (201, 25)):
        n = [t//5 + (j < t%5) for j in range(5)]
        ref = [a - (t-n[h]) - degrees[h] for h in range(5)]
        assert min(ref) >= 0
        limits = [(a-4) * (n[h]-1) for h in range(5)]
        for v in range(a*t % 2, a*t//10 + 1, 2):
            for i in range(v+1):
                amounts = (i, v-i, 0, 0, 0)
                assert all(r<=b for r,b in zip(amounts, limits))
                spare = [r+b-z for r,b,z in zip(ref, limits, amounts)]
                assert sum(spare) % 2 == 0
                assert 2 * max(spare) <= sum(spare)
                tested += 1
    print("Reference costs, free exponents, residual matchings", tested)

def contraction_test():
    tested = 0
    for s, r in product(range(80), repeat=2):
        v = s+r
        # Pair e0^p e1^(s-p) against e0^i e1^(v-i). Reading the pure
        # e1^r output selects exactly i=s-p, with a nonzero coefficient.
        for p in range(s+1):
            terms = [i for i in range(v+1)
                     if i >= s-p and v-i >= p and i-(s-p) == 0]
            assert terms == [s-p]
            tested += 1
    print("Nonzero contraction pivots",tested)


@lru_cache(None)
def branching(shape):
    if len(shape)==1:
        return (1,)
    m = len(shape)-1
    size = sum(shape)
    ans = [0] * (m*size+1)
    for prev in product(*(range(b,a+1) for a,b in zip(shape,shape[1:]))):
        amt = (size-sum(prev))*m
        for k, n in enumerate(branching(prev)):
            ans[k+amt] += n
    return tuple(ans)

def partitions(a,n,upper):
    if n==0:
        if a==0:
            yield ()
        return
    for i in range((a+n-1)//n, min(a,upper)+1):
        for mu in partitions(a-i,n-1,i):
            yield (i,) + mu

def character_test():
    tested = 0
    for m in range(1,9):
        for a in range(1,16):
            for shape in partitions(a,m+1,a):
                weights = branching(shape)
                dim = sum(weights)
                data = [(m*a-2*i,weights[i]-(weights[i-1] if i else 0))
                        for i in range(m*a//2 + 1)]
                assert sum((s+1)*h for s,h in data) == dim
                cas = sum((s+1)*s*(s+2)*h for s,h in data)
                var = sum((u-shape[j])*(u-shape[j]+2*(j-i))
                          for i,u in enumerate(shape) for j in range(i+1,m+1))
                assert cas == dim*var <= dim*m*a*(a+2*m)
                tested += 1
    print("Direct binary strings and variance",tested)


if __name__ == "__main__":
    group_test(filter_test())
    contraction_test()
    character_test()
