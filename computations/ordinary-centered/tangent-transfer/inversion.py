"""Check eigenvalues by evaluating highest polynomials and triangular inversion."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations,combinations
from math import factorial,prod


def value(c,kind):
    h=sum(Fraction(1,i) for i in range(1,c+1))
    factor=(-1)**c*factorial(c)
    if kind=="symmetric":
        return -factor*(2*h*c-3*c-2)/(c*(c-3)*(c+2))
    return -factor*2*(c*h-1)/(c*c*(c-1))

if not __debug__:
    raise RuntimeError("Assertions required")


def polynomial(c,kind):
    # Slots: 0,1,2 for singles, (i,j) for quadratic coordinates.
    # The last row and column of the bordered determinant carry singles.
    n,power = (2,2) if kind=='symmetric' else (3,1)
    v = {((0,),)*(c-2*power):1}
    for _ in range(power):
        out = Counter()
        for w in permutations(range(n+1)):
            if w[n]==n:
                continue
            s = (-1)**sum(j<i for r,i in enumerate(w) for j in w[r+1:])
            add = [tuple(x for x in sorted((i,j)) if x!=n) for i,j in enumerate(w)]
            for m,d in v.items():
                out[tuple(sorted(m+tuple(add)))] += s*d
        v = out
    return v


@cache
def coarsen(blocks):
    # Form all strictly coarser partitions to the indiscrete partition,
    # where the four outside letters precede the c single letters.
    limit = 1
    if len(blocks)<=limit:
        return ()
    ans = set()
    for i,j in combinations(range(len(blocks)),2):
        other = tuple(b for u,b in enumerate(blocks) if u!=i and u!=j)
        nxt = tuple(sorted(other+(tuple(sorted(blocks[i]+blocks[j])),)))
        ans.add(nxt)
        ans.update(coarsen(nxt))
    return tuple(ans)


def check(c,kind):
    p = c+4
    v = polynomial(c,kind)
    colors = ((1,1,1,1) if kind=='symmetric' else (1,1,2,2))+(0,)*c
    def test(pi):
        key = tuple(sorted(tuple(sorted(colors[i] for i in b)) for b in pi))
        d = v.get(key,0)
        f = prod(factorial(m) for m in Counter(key).values())
        return Fraction(d*f,2**sum(len(b)==2 and b[0]!=b[1] for b in key))

    initial = ((0,1),(2,3))+tuple((i,) for i in range(4,p))
    assert test(initial)
    # Start with E values on all labeled matchings. Solve E=Z diag(mu) P
    # by forward elimination in decreasing block count.
    by_size = {s:Counter() for s in range(1,c+3)}
    for t in combinations(range(p),4):
        singles = tuple((i,) for i in range(p) if i not in t)
        for j in range(1,4):
            pairs = ((t[0],t[j]),tuple(i for i in t if i not in (t[0],t[j])))
            pi = tuple(sorted(singles+pairs))
            by_size[c+2][pi] = test(pi)
    P = {}
    for s in range(c+2,0,-1):
        for pi,z in by_size[s].items():
            if z:
                for rho in coarsen(pi):
                    by_size[len(rho)][rho] -= z
                P[pi] = z/((-1)**(p-s)*prod(factorial(len(b)-1) for b in pi))
    # Eliminate downward from the selected distinct-index row. Coarser
    # partitions of every possible size are included.
    residual = {s:Counter() for s in range(1,c+3)}
    residual[c+2][initial] = 1
    ans = 0
    for s in range(c+2,0,-1):
        for pi,z in residual[s].items():
            ans += z*P.get(pi,0)
            for rho in coarsen(pi):
                residual[len(rho)][rho] -= z
    ratio = ans/test(initial)
    expected = value(c,kind)
    assert ratio==expected
    print(c,kind,ratio,flush=True)
    coarsen.cache_clear()


if __name__=='__main__':
    print("singletons symmetry coefficient")
    for c in range(2,7):
        check(c,'determinant')
        if c>=4:
            check(c,'symmetric')
