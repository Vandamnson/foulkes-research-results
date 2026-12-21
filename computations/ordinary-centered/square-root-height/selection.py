"""Check the boundary and rank of the original, unnormalized averaged transfer."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import prod
assert __debug__


def cost(g, p):
    q, r = divmod(p, g)
    return (p*p+q*g*g+r*r)//2


def check_boundary():
    n = 0
    for g in range(1,81):
        vals = [0]
        for i in range(1,301):
            vals.append(max(vals[i-j]+j*i for j in range(1,min(g,i)+1)))
            assert cost(g,i)==vals[-1]<=i*i
            if i<=g:
                assert cost(g,i)==i*i
            if g==1:
                assert cost(g,i)==i*(i+1)//2
            n += 1
    print("optimal boundary values", n)


def falling(n, k):
    return prod(range(n-k+1, n+1))


def transfer(P, a, g):
    # With one transverse color, each ordered donor chooses a subset
    # of the receivers. Aggregate old output positions after each choice.
    states = {((),(0,)*g):1}
    for v in P:
        row = Counter()
        for mask in product(range(2), repeat=g):
            k = sum(mask)
            mult = falling(v,k)*falling(a+g-v,g-k)
            if not mult:
                continue
            for (old, new), c in states.items():
                key = (tuple(sorted(old+(v-k,))),tuple(i+j for i,j in zip(new,mask)))
                row[key] += c*mult
        states = row
    out = Counter()
    for (old,new), c in states.items():
        out[tuple(sorted(old+new))] += c
    return out


def check_rank(a,g,L):
    assert L+g<a and Q(a+1,a-L+1)**g<2
    prime = 1000003
    assert all(prime%i for i in range(2,1001))
    pivots = defaultdict(dict)
    histogram = Counter()
    for P in combinations_with_replacement(range(a+1),a):
        if any(sum(P[:l])<=cost(g,l) for l in range(L+1,L+g+1)):
            continue
        p = max(i for i in range(L+1) if sum(P[:i])<=cost(g,i))
        histogram[p] += 1
        row = {k:v%prime for k,v in transfer(P,a,g).items() if v%prime}
        basis = pivots[sum(P)]
        while row:
            k = min(row)
            v = row[k]
            if k not in basis:
                c = pow(v,-1,prime)
                basis[k] = {t:w*c%prime for t,w in row.items()}
                break
            for t,w in basis[k].items():
                d = (row.get(t,0)-v*w)%prime
                if d:
                    row[t] = d
                else:
                    row.pop(t,None)
        else:
            raise AssertionError(P)
    rank = sum(map(len,pivots.values()))
    assert rank==sum(histogram.values())>0 and histogram[L]>0
    print("a g L",a,g,L,"rank",rank,"marked in input",sorted(histogram.items()))


if __name__=="__main__":
    check_boundary()
    for args in ((4,1,2),(5,1,2),(6,1,3),(7,1,3),(8,1,4),(6,2,2)):
        check_rank(*args)
