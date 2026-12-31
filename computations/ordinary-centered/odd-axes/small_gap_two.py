"""Exact Newton and Weyl calculation for the residual odd-width gap-two family."""
from functools import lru_cache
from itertools import combinations

@lru_cache(None)
def weak_compositions(total, length):
    if length == 1:
        return ((total,),)
    return tuple((first,) + tail for first in range(total + 1)
                 for tail in weak_compositions(total-first, length-1))

def remove_weight(shape, multiplicity, degree):
    """List signed shifted shapes from removing p_m[h_d]."""
    rank = len(shape)
    eta = tuple(x+rank-1-i for i, x in enumerate(shape))
    for comp in weak_compositions(degree, rank):
        shifted = tuple(x-multiplicity*y for x,y in zip(eta, comp))
        if min(shifted) < 0 or len(set(shifted)) < rank:
            continue
        inversions = sum(x < y for x, y in combinations(shifted, 2))
        previous = tuple(x-rank+1+i for i,x in enumerate(sorted(shifted, reverse=True)))
        yield previous, (-1)**inversions

@lru_cache(None)
def sym_cubes(shape):
    if not sum(shape):
        return 1
    n, rem = divmod(sum(shape),3)
    assert not rem
    numerator = 0
    for j in range(1,n+1):
        for previous, sign in remove_weight(shape, j, 3):
            numerator += sign * sym_cubes(previous)
    coefficient, rem = divmod(numerator,n)
    assert not rem and coefficient >= 0
    return coefficient

def multiply(shape, factors):
    if not factors:
        return sym_cubes(shape)
    j, d = factors[0]
    return sum(sign*multiply(previous,factors[1:])
               for previous, sign in remove_weight(shape, j, d))

def target(a,w):
    b = a + 2
    shape = (b+1,b+1,a-w) + ((2,) if w==1 else (3,1))
    assert tuple(sorted(shape,reverse=True)) == shape
    if w == 1:
        return multiply(shape, ((1,4),)) - multiply(shape, ((1,1),))
    numerator = multiply(shape, ((1,4),(1,4))) - multiply(shape, ((2,4),))
    assert numerator%2 == 0
    return (numerator//2 - multiply(shape, ((1,1),(1,4)))
            + multiply(shape, ((1,2),)))

if __name__ == '__main__':
    print('a b w target', flush=True)
    for a in range(3,20,2):
        for w in [1,2]:
            if a-w <= w:
                continue
            value=target(a,w)
            assert value>0
            print(a,a+2,w,value, flush=True)
