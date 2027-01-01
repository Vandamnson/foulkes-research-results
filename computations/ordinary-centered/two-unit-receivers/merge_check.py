#!/usr/bin/env python3
"""Degree codes, normalized phase checks, and baseline moments in Merge.md."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt


def means(g, n, m):
    prob = [Q(n-Q(2*m, g)-(m*(g-2) if i == g-1 else 0), g*(n-m))
            for i in range(g)]
    assert min(prob) > 0 and sum(prob) == 1
    for i, p in enumerate(prob):
        mean = g*p*(n-m) + m*(g-2)*(i == g-1)
        assert mean == n-Q(2*m, g)
    return len(prob)


def transitions(g, h, roles):
    delta = 10000*(h+g)
    table = {}
    count = 0
    for s in roles:
        def insert(q, i, b, a):
            assert q not in table
            assert q >= 0 and not 30 <= q % 1000 <= 90
            assert g-2+q >= 0
            assert (2-s)-b+g-2+q-a == g
            table[q] = (s, i, b, a)
        insert(s, 0, 0, 0)
        for i in range(1, h+1):
            b = 1000*(i-1)+9+4*s
            for q in (b, b+2):
                insert(q, i, 1, q-s-1)
            for t in (1, 2, 39, 10000):
                assert sqrt(t+b-s+1)-sqrt(t+b-s-1) < 1
                assert sqrt(t+b-s-1) >= sqrt(t)
            for u, v in product(range(1, 21), (-8, 8)):
                loss = delta*u+1000*i+100+v
                insert(s+loss, i, loss, 0)
    for q, (s, _, _, _) in table.items():
        assert q+1 not in table
        # At degree g with s=2 test every ordered internal transition.
        if q == s == 2:
            supports = {tuple(g*int(i == j) for i in range(g)) for j in range(g)}
            for w in supports:
                j = w.index(g)
                for i in range(g):
                    if i != j:
                        new = tuple(v+(r == i)-(r == j) for r, v in enumerate(w))
                        assert new not in supports
                        count += 1
    return len(table), count


def angles():
    # Squared change of the two-coordinate record is bounded by (2 pi / B)^2.
    from math import cos, sin, pi
    count = 0
    for B in range(4, 105):
        def label(x):
            theta = max(0, min(pi/2, (x-B/4)*2*pi/B))
            return cos(theta), sin(theta)
        for x in range(B):
            assert sum((p-q)**2 for p,q in zip(label(x), label(x+1))) <= (2*pi/B)**2
            count += 1
    return count


if __name__ == "__main__":
    print("baseline means", sum(means(g, 10**6, m)
          for g in range(2, 21) for m in (1, 200, 1000)))
    res = [transitions(g, h, roles) for g, h, roles in
           product(range(2, 21), (1, 3, 12, 37), ((0, 2), (1,)))]
    print("decoded degrees", sum(x for x, y in res))
    print("internal new-letter transitions", sum(y for x, y in res))
    print("record changes", angles())
