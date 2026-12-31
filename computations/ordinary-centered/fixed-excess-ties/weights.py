"""Two-row weight multiplicities with and without column symmetries.

For the equal-degree groups compute the character averages by cycle
counts and check them independently using symmetric and exterior powers
on binary monomials. The final tests concern asymptotic regimes.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import factorial


def mul(tab, a, step, degree):
    # Sliding sum for multiplication by 1+x^step+...+x^(a*step).
    out = [0]*(degree+1)
    end = step*(a+1)
    for i in range(degree+1):
        out[i] = tab[i] + (out[i-step] if i>=step else 0)
        if i>=end:
            out[i] -= tab[i-end]
    return out


def with_factors(parts, h):
    # A binary highest multiplicity is the difference at exponents h,h-1.
    tab = [1]+[0]*h
    for a, step in parts:
        tab = mul(tab, a, step, h)
    return tab[h] - (tab[h-1] if h else 0)


def ordered(alpha, h):
    assert 0<=2*h<=sum(alpha)
    return with_factors(((a, 1) for a in alpha), h)


@cache
def cycles(n):
    # Return lengths of cycles and number of permutations of each type.
    if not n:
        return {(): 1}
    counts = Counter()
    for k in range(1,n+1):
        ways = factorial(n-1)//factorial(n-k)
        for tail, value in cycles(n-k).items():
            counts[tuple(sorted((k,)+tail))] += ways*value
    assert sum(counts.values())==factorial(n)
    return dict(counts)


def averages(beta, h):
    block = list(Counter(beta).items())
    den = 1
    for _, e in block:
        den *= factorial(e)
    sym = alt = 0
    for types in product(*(cycles(e).items() for _,e in block)):
        factors = []
        coeff = 1
        for (a,e),(lengths,count) in zip(block,types):
            assert sum(lengths)==e
            factors.extend((a, step) for step in lengths)
            coeff *= count
        value = coeff*with_factors(factors,h)
        sym += value
        alt += (-1)**(len(beta)-len(factors))*value
    assert sym%den==alt%den==0
    return sym//den, alt//den


def powers(beta,h,alternating):
    # Weakly or strictly increasing tuples of second-letter exponents.
    # Subtract a staircase in the strict case. Then take the Gaussian
    # binomial giving partitions in an e by a rectangle.
    offset = 0
    tab = [1]+[0]*h
    for a,e in Counter(beta).items():
        if alternating:
            offset += e*(e-1)//2
            a -= e-1
        if a<0 or offset>h:
            return 0
        for i in range(1,e+1):
            for j in range(h,a+i-1,-1):
                tab[j] -= tab[j-a-i]
            for j in range(i,h+1):
                tab[j] += tab[j-i]
    return tab[h-offset]-(tab[h-offset-1] if h>offset else 0)


def check(beta,h):
    assert 0<=2*h<=sum(beta)
    got = averages(beta,h)
    assert min(got)>=0
    assert got==tuple(powers(beta,h,alt) for alt in [False,True])
    return got


def finite():
    # For two rectangular rows and a transposition use the much smaller
    # correction (5,5) in rank five. The first two columns have common
    # degree. Use Δ12 Δ34 Δ14 Δ25 Δ35 and replace Δ12 Δ34 by Δ13 Δ24.
    # Their ratio changes under (12), giving the required 2 by 2 minor.
    cases = positive = 0
    for u in range(1,20):
        for d in range(u+1):
            for x in range(0,u//2+1):
                for y in range(0,x+1):
                    z = 2*u-2*d-x-y
                    if not y<=z<=u:
                        continue
                    gamma = (d,d,x,y,z)
                    old = ordered(gamma,u)
                    beta = tuple(t+2 for t in gamma)
                    full = ordered(beta,u+5)
                    trace = with_factors([(d+2,2)]+[(t,1) for t in beta[2:]],u+5)
                    assert (full+trace)%2==0
                    assert full-abs(trace)>=old
                    cases += 1
                    positive += old>0
    print('transposition correction tests',cases,'positive',positive)


def family(kind):
    ratios = []
    tiny = 0
    for k in range(24,121):
        if kind=='short':
            v = k**5-(k**5+k+4)%6
            alpha = (v,k,1,1,1,1)
            h = k
            assert k**5>=v
        else:
            v = 3*k-2
            alpha = (v,v,1,1,1,1)
            h = v+2
        N = sum(alpha)
        mean = N//6
        lam = (N-h,h,0,0,0,0)
        old = ordered(alpha,h)
        assert old>0
        for d in [0,mean//3,2*mean//3]:
            beta = (mean+d,)*3+(mean-d,)*3
            assert sum(beta)==N
            slack = min(sum(lam[:i])-sum(beta[:i]) for i in range(1,6))
            assert 20*slack>=v
            sym,alt = check(beta,h)
            assert min(sym,alt)>0
            if min(sym,alt)<old:
                tiny += 1
            ratios.append(Fraction(min(sym,alt),old))
            if k in [24,60,120] and not d:
                print(kind,'v',v,'second row',h,'input',old,
                      'symmetric',sym,'alternating',alt)
    print(kind,'tests',len(ratios),'minimum ratio',min(ratios),
          'below unscaled input',tiny)


if __name__=='__main__':
    finite()
    family('short')
    family('equal')
