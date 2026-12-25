"""Column functionals in the tensor metric and the trace used for the empty factors."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb
from random import Random

rng = Random(112373)


def error(d, f, e, size, marked):
    # Set the diagonal variable to one and expand the others.
    p = Counter({(0,)*(size-1): 1})
    for step in [d-1]*f+[d+1]*e:
        q = Counter(p)
        for mon, c in p.items():
            for j in range(size-1):
                m = list(mon)
                m[j] += step
                q[tuple(m)] += c
        p = q
    a = (d-1)*f+(d+1)*e
    L = (8*(d+1)*(e+f+1)-a+d-3)//(d-2) if marked else 0
    m = a+(d-2)*L
    err = Fraction(-1)
    for mon, c in p.items():
        n = m
        denom = 1
        for j in mon:
            denom *= comb(n, j)
            n -= j
        err += Fraction(c*c, denom)
    return err


for d in (5, 8, 13, 21, 32, 47, 64):
    f, e = 4, 7
    before, after = [error(d, f, e, 3, b) for b in (False, True)]
    assert before > 1 and 0 < after < Fraction(1, d**4)
    print("d", d, "two off-diagonal variables, squared errors %.6g %.6g" %
          (before, after))

tested = 0
for d in (64, 129, 241, 512):
    assert 3*d**5 < 8**((d-1)//2)
    for l in (1, 2, 3, 6, 13):
        lists = d//l
        for M in (0, 1, 10**4, 10**30, 10**100):
            counts = [rng.randrange(M+1) for _ in range(l+2)]
            total = sum(counts)
            f = [2*((total+d-1-j)//d) for j in range(d)]
            e = [0]*d
            for i, n in enumerate(counts):
                for j in range(lists):
                    r = (n+lists-1-j)//lists
                    for k in range(l):
                        e[j*l+k] += r*(6-(l > 1 and i == k))
            assert sum(f) == 2*total
            assert sum(e) == 6*total*l-(sum(counts[:l]) if l > 1 else 0)
            A = 8*(d+1)*(1+max(u+v for u, v in zip(e, f)))
            a = [u*(d+1)+v*(d-1) for u, v in zip(e, f)]
            L = [(A-z+d-3)//(d-2) for z in a]
            m = [z+(d-2)*w for z, w in zip(a, L)]
            assert A <= min(m) <= max(m) < A+d
            assert sum(m)+sum(L) == sum(a)+(d-1)*sum(L)
            for i in range(l):
                block = m[i::l]
                s = len(block)
                val = s*sum(x*x for x in block)-sum(block)**2
                assert 0 <= val <= s*s*d*d
            tested += 1
print(tested, "column balancing tests, including 100-digit input degrees")


def compositions(m, d):
    if d == 1:
        yield (m,)
        return
    for h in range(m+1):
        for rest in compositions(m-h, d-1):
            yield (h,)+rest


for d, X in [(2, 7), (3, 9), (4, 5), (5, 3)]:
    weights = list(compositions(d-1, d))
    G = len(weights)
    # Trace of the square of diag(1,-1,0,...). Uniform weak compositions
    # are equivalently multisets of the weight basis.
    z = [mu[0]-mu[1] for mu in weights]
    total = sum(sum(z[i] for i in a)**2
                for a in combinations_with_replacement(range(G), X))
    n = comb(X+G-1, G-1)
    assert total*G*(G+1) == n*X*(X+G)*sum(x*x for x in z)
    cas = Fraction((d-1)*(d-1)*(2*d-1), d)
    assert Fraction(total*(d*d-1), 2*n) == cas*Fraction(X*(X+G), G+1)
    print("d X G trace dimension", d, X, G, total, n)
