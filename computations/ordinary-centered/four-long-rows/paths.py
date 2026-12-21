"""Balanced and ordinary paths, principal minors, and joint lower-tail events."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import prod, comb


def parts(v, m, cap):
    if m == 0:
        if not v:
            yield ()
        return
    for i in range((v+m-1)//m, min(cap, v)+1):
        for x in parts(v-i, m-1, i):
            yield (i,)+x


@cache
def child(a):
    return tuple(product(*(range(y, x+1) for x, y in zip(a, a[1:]))))


@cache
def dim(a):
    f = prod((F(a[i]-a[j]+j-i, j-i)
              for i, j in combinations(range(len(a)), 2)), start=F(1))
    assert f.denominator == 1
    return int(f)


@cache
def balanced(a, d):
    if len(a) == 1:
        return int(a == (d,))
    return sum(balanced(c, d) for c in child(a) if sum(c) == (len(a)-1)*d)


@cache
def minor(a, h):
    return F(sum(prod(x+h-1-i for i, x in enumerate(sub))
                 for sub in combinations(a, h)), comb(len(a), h))


@cache
def hits(a, d, q, events):
    # Rows q, M-1 on the tail are indexed starting at one.
    # A positive degree d imposes a unique lifted first part.
    m = len(a)+1
    if events and events[0][0] == m:
        if (a[q-1] if len(a) >= q else 0) >= events[0][1]:
            return 0
        events = events[1:]
    if not a:
        assert not events
        return 1
    if not d and not events:
        return dim(a)
    return sum(hits(b, d, q, events) for b in child(a)
               if not d or m*d-sum(a) >= (m-1)*d-sum(b) >= a[0])


@cache
def row_count(P, q, M, events):
    # Direct enumeration on one row, without interlacing.
    counts = [1]+[0]*P
    cut = dict(events)
    for letter in range(1, M):
        for i in range(1, P+1):
            counts[i] += counts[i-1]
        if letter+1 in cut:
            for i in range(cut[letter+1], P+1):
                counts[i] = 0
    return counts[P]*comb(P+M-2, M-2)**(q-1)


if __name__ == "__main__":
    nlabels = nminors = tests = strict = active = 0
    for M, d in product(range(3, 8), range(1, 4)):
        for a in parts(M*d, M, M*d):
            K = balanced(a, d)
            tail = a[1:]
            assert 0 < K == hits(tail, d, 0, ()) <= dim(tail)
            nlabels += 1
            assert dim(a) == sum(dim(c) for c in child(a))
            for h in range(1, M):
                av = sum(minor(c, h)*balanced(c, d) for c in child(a)
                         if sum(c) == (M-1)*d)
                assert av == K*minor(a, h)
                nminors += 1
            for p in range(2, min(M-1, 4)+1):
                q = p-1
                P = a[q]
                if M < p+2 or P < 2:
                    continue
                rect = (P,)*q+(0,)*(M-1-q)
                for i, j in combinations(range(p, M), 2):
                    for u, v in sorted({(1, 1), (P, 1), (P, P), (P, max(1, P//2))}):
                        events = ((j, u), (i, v))
                        B = hits(tail, d, q, events)
                        A = hits(tail, 0, q, events)
                        R = hits(rect, 0, q, events)
                        assert B <= A
                        assert A*dim(rect) <= R*dim(tail)
                        assert R <= row_count(P, q, M, events)
                        active += 0 < B < K
                        strict += A*dim(rect) < R*dim(tail)
                        tests += 1
    assert active and strict
    print("Labels with exact tail lifting and ordinary branching:", nlabels)
    print("Conditional Capelli averages:", nminors)
    print("Two-rank events, nontrivial balanced events:", tests, active)
    print("Strict rectangle inequalities:", strict)
