"""Signed source character via a six-edge multigraph and Weyl alternation."""
from itertools import combinations, permutations, product
from functools import lru_cache
from math import comb

I = range(4)


def pairs(deg):
    # Count nonnegative multiplicities on six edges with given vertex sums.
    if min(deg) < 0 or sum(deg) % 2:
        return 0
    a,b,c,d = deg
    n = sum(deg)//2
    # At vertex 0 split a into the three incident edges. On the
    # opposite edges the entries are n-a-b, n-a-c, n-a-d plus these.
    free = a-sum(max(0,a+i-n) for i in (b,c,d))
    return comb(free+2,2) if free>=0 else 0


def shifts():
    # Each Z triple omits one letter. The relation series after
    # transposition is the reciprocal of the four factors 1+x_i.
    for e in range(5):
        for j in range(e+1):
            for c in range((e-j)//2+1):
                r = e-j-2*c
                for y in combinations(I,e):
                    for z in combinations(I,j):
                        for w in product(range(r+1),repeat=4):
                            if sum(w)==r:
                                move = tuple((i in y)+j-(i in z)+c+w[i] for i in I)
                                yield e+j+c,move,(-1)**r


terms = list(shifts())


@lru_cache(None)
def weight(a,deg):
    out = 0
    for sites,move,sign in terms:
        if sites>a:
            continue
        x = tuple(u-v for u,v in zip(deg,move))
        assert sum(x)==2*(a-sites)
        out += sign*pairs(x)
    return out


def source(a,v):
    gamma = (a-v,)*2+(v,)*2
    out = 0
    for p in permutations(I):
        deg = tuple(sorted(x-i+p[i] for i,x in enumerate(gamma)))
        if min(deg)<0:
            continue
        sign = (-1)**sum(p[i]>p[j] for i,j in combinations(I,2))
        out += sign*weight(a,deg)
    return out


if __name__ == "__main__":
    for a in (2,4,6,8,10,12,14,16,18,20,22,24,30,40,50):
        line = []
        for v in range(1,a//2+1):
            lam = (a+4,)*v+(a+2,)*(a-2*v)+(a,)*(v-1)+(0,)
            assert len(lam)==a and sum(lam)==a*(a+1)
            x = source(a,v)
            assert x==min(v,4)-(2*v==a and v>=2),(a,v,x)
            line.append(x)
        print("a",a,"S from v=1 to a/2",*line)
