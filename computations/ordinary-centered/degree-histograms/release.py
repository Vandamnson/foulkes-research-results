"""Coefficient map of (19) on full polynomial spaces over the rationals."""
from collections import Counter
from functools import cache
from itertools import product
from math import comb, factorial, prod


def compositions(d,n):
    if n==1:
        yield (d,)
    else:
        for i in range(d+1):
            for rest in compositions(d-i,n-1):
                yield (i,)+rest


@cache
def expand(mon,r):
    # (sum u_j Y_{ji})^mon_i, multiplied over the letters i.
    terms = []
    for rows in product(*(tuple(compositions(k,r)) for k in mon)):
        cols = tuple(zip(*rows))
        amount = prod(factorial(d) for d in mon)//prod(factorial(d) for row in rows for d in row)
        terms.append((tuple(map(sum,cols)),cols,amount))
    return terms


def rank_fixed(length, released, rest):
    # Each matrix column is a polynomial monomial. Row keys encode the
    # monomial in u and the residual polynomial monomial after substitution.
    P = 1000003
    r = len(rest)
    echelon = {}
    total = 0
    for mon in product(*(tuple(compositions(d,length)) for d in (released,)+rest)):
        total += 1
        vec = Counter()
        for selected,cols,k in expand(mon[0],r):
            degrees = tuple(tuple(x+y for x,y in zip(extra,old)) for extra,old in zip(cols,mon[1:]))
            assert sum(selected) == released
            assert tuple(map(sum,degrees)) == tuple(x+y for x,y in zip(rest,selected))
            vec[selected,degrees] += k
        while vec:
            first = min(vec)
            val = vec[first]
            if first not in echelon:
                inv = pow(val,-1,P)
                echelon[first] = {k:v*inv%P for k,v in vec.items()}
                break
            for k,v in echelon[first].items():
                vec[k] = (vec[k]-val*v)%P
                if not vec[k]:
                    del vec[k]
    assert total == prod(comb(length+d-1,d) for d in (released,)+rest)
    return len(echelon), total


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    passed = columns = peak = 0
    for length,r in [(1,2),(2,2),(2,3),(3,3),(3,4),(4,4)]:
        for rel in range(4):
            for rest in [(1,)*r,(2,)+(0,)*(r-1),(1,)*(r-1)+(0,)]:
                rank,size = rank_fixed(length,rel,rest)
                assert rank == size
                passed += 1
                columns += size
                peak = max(peak,size)
    print("Full ranks at sufficient dimension, total columns, largest",passed,columns,peak)
    for length in range(2,5):
        r = length-1
        rank,size = rank_fixed(length,1,(1,)*r)
        # All determinants vanish, since the first vector is now dependent.
        assert rank < size
        print("One too few ordinary vectors, dimension, rank, columns",length,rank,size)
