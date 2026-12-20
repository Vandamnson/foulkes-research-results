"""Test a change in two of the retained blocks in adjacent degrees."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import prod

P = 1000003
assert __debug__


def patterns(n, cap, d):
    if n == 0:
        if d == 0:
            yield ()
        return
    for j in range(min(d, cap), (d+n-1)//n-1, -1):
        for part in patterns(n-1, j, d-j):
            yield (j,) + part


def rank(columns, p=P):
    pivots = {}
    for col in columns:
        v = {k: c % p for k, c in col.items() if c % p}
        while v:
            pivot = max(v)
            if pivot not in pivots:
                inv = pow(v[pivot], -1, p)
                pivots[pivot] = {k: c*inv % p for k, c in v.items()}
                break
            factor = v[pivot]
            for k, c in pivots[pivot].items():
                value = (v.get(k, 0)-factor*c) % p
                if value:
                    v[k] = value
                else:
                    v.pop(k, None)
    return len(pivots)


def ordered(u):
    return tuple(sorted(u, reverse=True))


def split(u):
    a = len(u)
    b = a+1
    terms = Counter()
    for s in product(*(range(int(i == b), 1+int(i > 0)) for i in u)):
        v = ordered(i-j for i, j in zip(u, s))
        terms[v, sum(s)] += prod(i if j else b-i for i, j in zip(u, s))
    return terms


@cache
def exchange(u):
    a = len(u)
    terms = Counter()
    for i, j in combinations(range(a), 2):
        for s, t in product(range(2), repeat=2):
            c = (u[i] if s else a-u[i]) * (u[j] if t else a-u[j])
            if not c:
                continue
            v = list(u)
            v[i] += t-s
            v[j] += s-t
            terms[ordered(v)] += c
    assert sum(terms.values()) == a**3*(a-1)//2
    return terms


def apply(u):
    plain, changed = Counter(), Counter()
    for (v, j), c in split(u).items():
        plain[ordered(v+(j,))] += c
        for w, m in exchange(v).items():
            changed[ordered(w+(j,))] += c*m
    return plain, changed


def tests(a, d):
    cols = [apply(u) for u in patterns(a, a+1, d)]
    n = len(cols)
    assert n == sum(1 for _ in patterns(a+1, a, d))
    degree = a**3*(a-1)//2
    for plain, changed in cols:
        assert sum(plain.values()) == (a+1)**a
        assert sum(changed.values()) == degree * sum(plain.values())
    corrected = (Counter({k: degree*c for k, c in x.items()}) + y for x, y in cols)
    return n, rank(x for x, y in cols), rank(y for x, y in cols), rank(corrected)


if __name__ == "__main__":
    assert all(P % t for t in range(2, 1001))
    print("Adjacent binary matrices. Prime", P)
    print("a  second weight  dimension  rank T1  rank E1  rank R1")
    for a in range(3, 16):
        d = a+1
        n, top, swap, corrected = tests(a, d)
        assert top == n-1 and swap == corrected == n
        print(a, d, n, top, swap, corrected)
