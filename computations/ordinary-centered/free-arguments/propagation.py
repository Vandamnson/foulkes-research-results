"""Direct tests of the path expansion, including common transfers."""
from itertools import combinations, permutations
from math import comb, factorial, prod

assert __debug__


def move(p, i, j):
    """E_ij on a two-letter polynomial. A key is a tuple of exponent pairs."""
    out = {}
    for word, z in p.items():
        for b, n in enumerate(word[j]):
            if not n:
                continue
            w = list(word)
            w[j] = tuple(u-int(k == b) for k, u in enumerate(word[j]))
            w[i] = tuple(u+int(k == b) for k, u in enumerate(word[i]))
            v = tuple(w)
            out[v] = out.get(v, 0)+z*n
    return out


def gram(p, X, S):
    for j in sorted(S):
        p = move(p, -1, j)
    for j in sorted(X):
        p = move(p, j, -1)
    return p


def grouped(p, X, S):
    # X is always {0,...,k-1}. S\X is the set of path sources.
    result = {}
    paths = 0
    for L in range(1, len(X)+1):
        for seq in permutations(sorted(X), L):
            sources = sorted(S-X)
            # Split seq into a nonempty ordered list per source.
            for cuts in combinations(range(1, L), len(sources)-1):
                stops = cuts+(L,)
                if {seq[t-1] for t in stops} != X-S:
                    continue
                block = p
                start = 0
                for s, t in zip(sources, stops):
                    path = (s,)+seq[start:t]
                    for j in range(len(path)-1, 0, -1):
                        block = move(block, path[j], path[j-1])
                    start = t
                rest = X-set(seq)
                paths += 1
                for word, v in gram(block, rest, rest).items():
                    result[word] = result.get(word, 0)+v
    return paths, result


def verify(a, k, q):
    X = set(range(k))
    total = cases = 0
    for s in combinations(range(k+q), k):
        S = set(s)
        if S == X:
            continue
        for offset in [0, 1]:
            exps = []
            for i in range(k+q):
                n = a-int(i not in S)
                u = (i+offset+1) % (n+1)
                exps.append((u, n-u))
            p = {tuple(exps+[(0, 0)]): 1}
            count, rhs = grouped(p, X, S)
            assert rhs == gram(p, X, S)
            total += count
            cases += 1
    expected = sum(comb(q+L-1, L)*fall(k, L) for L in range(1, k+1))
    assert total == 2*expected
    return cases, total


def fall(x, j):
    return prod(range(x-j+1, x+1))


def direct(r, c, k, t):
    # Columns of a square matrix Y, test det(Y)^r times first-letter powers.
    return sum(comb(k-t, j)*fall(r, j)*c**(k-j)*factorial(k-j) for j in range(k-t+1))


def determinant(a, r, k, q):
    c = a-r
    norm = direct(r, c, k, 0)
    assert norm >= fall(a, k)
    total = 0
    for t in range(1, min(k, q)+1):
        value = direct(r, c, k, t)
        rhs = sum(factorial(t)*fall(k-t, L-t)*comb(L-1, t-1)
                  *c**L*direct(r, c, k-L, 0) for L in range(t, k+1))
        assert value == rhs
        total += comb(k, t)*comb(q, t)*value
    upper = sum(comb(q+L-1, L)*fall(k, L)*(c+1)**L*fall(a, k-L)
                for L in range(1, k+1))
    assert total*fall(a, k) <= upper*norm
    if 2*k*q*(c+1) <= a-k+1:
        assert total < norm
    return total, norm


if __name__ == "__main__":
    print("direct binary expansion")
    print("a k q comparisons path_systems")
    for args in [(4, 1, 3), (5, 2, 3), (5, 3, 3), (6, 4, 2)]:
        print(*args, *verify(*args))
    cases = 0
    for a in [9, 12, 21, 50, 101, 201]:
        for r in range(3, a, 2):
            for k in range(1, min(a, 9)):
                for q in range(1, min(a-k+1, 10)):
                    determinant(a, r, k, q)
                    cases += 1
    print("square determinant tests:", cases)
    print("a r k q off_diagonal_sum diagonal")
    for args in [(11, 9, 2, 1), (23, 21, 2, 2), (41, 39, 3, 2), (121, 117, 3, 3)]:
        print(*args, *determinant(*args))
