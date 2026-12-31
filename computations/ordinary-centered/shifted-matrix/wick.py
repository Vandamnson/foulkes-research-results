"""Rational checks of the cubic Gaussian moment and the Taylor bounds in §5."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations, product
from math import prod


def basis(n):
    """Unordered triples and matrix integrating products of two cubics."""
    triples = list(combinations_with_replacement(range(n), 3))
    weights = [len(set(permutations(a))) for a in triples]
    moment = (1, 0, 1, 0, 3, 0, 15)
    gram = []
    for i, a in enumerate(triples):
        for j, b in enumerate(triples[:i+1]):
            word = a+b
            integral = prod(moment[word.count(k)] for k in set(word))
            if integral:
                gram.append((i, j, integral*weights[i]*weights[j]*(1+(i != j))))
    return triples, gram


def check(n, triples, gram, coefficients):
    """Compute the degree-six integral by independent one-variable moments."""
    exact = sum(d*coefficients[i]*coefficients[j] for i, j, d in gram)
    C = {p: c for a, c in zip(triples, coefficients) for p in permutations(a)}
    cross = sum(x*x for x in C.values())
    trace = sum(sum(C[i, j, j] for j in range(n))**2 for i in range(n))
    assert exact == 6*cross+9*trace
    # Each fiber norm is at most the trilinear operator norm.
    largest = max(sum(C[i, j, k]**2 for k in range(n))
                  for i, j in product(range(n), repeat=2))
    assert 0 <= exact <= 15*n*n*largest


def cubic_checks():
    counts = []
    for n in range(1, 10):
        triples, gram = basis(n)
        count = 0
        if n <= 3:
            alphabet = (-1, 0, 1) if n <= 2 else (-1, 1)
            for coeff in product(alphabet, repeat=len(triples)):
                check(n, triples, gram, coeff)
                count += 1
        for seed in range(1, 18):
            coeff = [Q(((i+1)**2+13*seed*i+7*seed) % 29 - 14, 1+(i+seed) % 5)
                     for i in range(len(triples))]
            check(n, triples, gram, coeff)
            count += 1
        counts.append(count)
    print("Cubic Gaussian checks, dimensions 1 through 9", counts, "total", sum(counts))


def remainder_checks():
    # Bound the absolute series using exp(x)<=1/(1-x) for 0<=x<1.
    count = 0
    for eps in (1, -1):
        for r in ([Q(i, 100) for i in range(1, 201)]
                  + [Q(1, 2**j) for j in range(1, 101)]
                  + [Q(2**j) for j in range(1, 101)]):
            if eps == -1 and r > Q(26, 100):
                continue
            v, Lmb = r*(1+eps*r), 1+r
            h = r/(1+eps*r)
            x = h/(1-1/(16*Lmb))
            assert 0 < x < 1
            assert x*(1+x)/(1-x)**3 <= 14*v*Lmb
            assert x*(1+4*x+x*x)/(1-x)**4 <= 36*v*Lmb**2
            if eps == 1:
                assert 1-x >= Q(7, 8)/Lmb
            else:
                assert x <= Q(2, 5) and v*Lmb**2 >= r
            count += 1
    assert Q(107, 100)*6*Q(8, 7)**4 <= 36
    assert Q(107, 74)*Q(276, 100)/Q(3, 5)**4 <= 36
    assert 36*3**4 <= 3072
    assert Q(3072, 24)*4**4*4 == 2**17
    assert Q(2**17, 2**40) == Q(1, 2**23)
    assert Q(128, 6)**2 <= 24**2*Q(95, 100)**3
    assert 15*24**2*4 == 34560
    assert Q(34560, 2**40) < Q(1, 2**24)
    assert Q(1, 2**12)+Q(1, 2**23-1) < Q(1, 1000)
    print("Geometric and Bernoulli derivative series tests", count)
    print("Checked fourth remainder <= 2^-23 and cubic second moment < 2^-24")


if __name__ == "__main__":
    cubic_checks()
    remainder_checks()
