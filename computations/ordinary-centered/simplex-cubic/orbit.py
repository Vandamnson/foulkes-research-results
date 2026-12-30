"""Labeled cubic networks, tested over the integers after clearing n denominators."""
from itertools import product
from math import prod
from random import Random

rng = Random(307)


def random_vector(n):
    p = [rng.randrange(-5,6) for _ in range(n-1)]
    return p+[-sum(p)]


def power(n, indices):
    return sum(prod(v[i] for v in indices) for i in range(n))


def network(n, free, edges):
    total = 0
    for a in product(range(n), repeat=len(free)):
        total += (prod(n*int(a[i]==a[j])-1 for i,j in edges)
                  *prod(x[a[i]] for i,leg in enumerate(free) for x in leg))
    return total


def expand(n, free, edges):
    out = 0
    for choices in product([0,1], repeat=len(edges)):
        groups = list(range(len(free)))
        for use,(i,j) in zip(choices,edges):
            if use:
                left,right = groups[i],groups[j]
                groups = [left if x==right else x for x in groups]
        blocks = [[v for i,leg in enumerate(free) if groups[i]==g for v in leg]
                  for g in sorted(set(groups))]
        assert sum(max(0,len(b)-2) for b in blocks) <= len(free)
        k = sum(choices)
        out += n**k*(-1)**(len(edges)-k)*prod(power(n,b) for b in blocks)
    return out


def main():
    for n in range(2,8):
        for j in range(2,12):
            v = [random_vector(n) for _ in range(j+1)]
            h = [prod(x[i] for x in v[:-2]) for i in range(n)]
            t = [prod(x[i] for x in v[-2:]) for i in range(n)]
            lhs = sum(h[r]*t[s]*(n*int(r==s)-1) for r,s in product(range(n),repeat=2))
            assert lhs == n*power(n,v)-power(n,v[:-2])*power(n,v[-2:])
        count = loops = cycles = 0
        for k in range(1,5):
            for m in range(3*k//2+1):
                for _ in range(4):
                    slots = list(range(k))*3
                    rng.shuffle(slots)
                    edges = list(zip(slots[:2*m:2],slots[1:2*m:2]))
                    free = [[] for _ in range(k)]
                    for i in slots[2*m:]:
                        free[i].append(random_vector(n))
                    assert network(n,free,edges) == expand(n,free,edges)
                    count += 1
                    loops += int(any(i==j for i,j in edges))
                    cycles += int(m>=k)
        print('sites',n,'recursions',10,'networks',count,'with loops',loops,'edges >= vertices',cycles)


if __name__ == '__main__':
    main()
