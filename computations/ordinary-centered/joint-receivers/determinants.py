"""Independent integer and truncated-determinant checks for the clean construction."""
from itertools import permutations
from collections import Counter
from math import factorial

def detcoeff(n, p):
    M = p - 1
    terms = []
    for perm in permutations(range(n)):
        word = tuple((int(perm[i] == j) for i in range(n) for j in range(n)))
        sign = (-1) ** sum((perm[i] > perm[j] for i in range(n) for j in range(i + 1, n)))
        terms.append((word, sign))
    coeff = {(0,) * (n * n): 1}
    for _ in range(M):
        D = Counter()
        for w, v in coeff.items():
            for u, t in terms:
                D[tuple((x + y for x, y in zip(w, u)))] += v * t
        coeff = D
    for w, v in coeff.items():
        den = 1
        for e in w:
            den *= factorial(e)
        assert v % p == factorial(M) ** n // den % p != 0
    tests = 0
    for size in range(2, min(M, n) + 1):
        for length in range(1, M // (size - 1) + 1):
            if size + M - length * (size - 1) != n:
                continue
            prefix = tuple((length * int(i != j) if j < size else 1 for i in range(size) for j in range(n)))
            completions = [v for w, v in coeff.items() if w[:len(prefix)] == prefix]
            assert completions and all((v % p for v in completions))
            tests += 1
    print('size', n, 'prime', p, 'monomials', len(coeff), 'probe patterns', tests)
for n, p in [(2, 3), (3, 3), (3, 5), (4, 3), (4, 5), (3, 7)]:
    detcoeff(n, p)
