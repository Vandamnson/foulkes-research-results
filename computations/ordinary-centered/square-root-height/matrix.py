"""Check the averaging matrix, exponential substitution and column bounds over Q."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"several-free-slots"))
from blocks import derivative, falling

assert __debug__
zero = (0, 0)
red, blue = (1, 0), (0, 1)


def lists(items):
    return tuple(sorted(t for t in items if sum(t)))


def clean(row):
    return {key:c for key, c in row.items() if c}


def weight(P, a):
    return Q(1, prod(comb(a, sum(v)) for v in P))


def ordered(P, a, g):
    baseline = prod(falling(a+g-sum(t), g) for t in P)
    return {lists(k): Q(c, baseline)*weight(k, a)/weight(P, a)
            for k, c in derivative(P, a, g).items()}


def symbol(P, a, g):
    # Multiply by the receiver polynomial g times. Its variables remember
    # which colors have been used from each input. Never move a letter twice.
    l = len(P)
    powers = {((zero,)*l, ()): Q(1)}
    choices = []
    for delta in product(*[[zero]+[v for i, v in enumerate((red, blue)) if t[i]] for t in P]):
        new = tuple(map(sum, zip(*delta)))
        choices.append((delta, new, Q(1, comb(a, sum(new)))))
    for _ in range(g):
        more = defaultdict(Q)
        for (used, W), z in powers.items():
            for delta, new, coeff in choices:
                if sum(new) and len(W) == l:
                    continue
                u = tuple((x[0]+y[0], x[1]+y[1]) for x, y in zip(used, delta))
                if any(x[i]>t[i] for x, t in zip(u, P) for i in (0, 1)):
                    continue
                more[u, lists(W+(new,))] += z*coeff
        powers = more
    norm = prod(comb(sum(t), t[0]) for t in P)
    out = defaultdict(Q)
    for (used, W), coeff in powers.items():
        rest = tuple((t[0]-x[0], t[1]-x[1]) for t, x in zip(P, used))
        k = lists(W+rest)
        if len(k)<=l:
            out[k] += coeff*prod(comb(sum(t), t[0]) for t in rest)/norm
    return clean(out)


@lru_cache(None)
def change_one(t, delta):
    # Polarization of W(v) exp(-delta W_1(v)).
    n = sum(t)
    row = defaultdict(Q)
    for r in range(t[0]+1):
        for b in range(t[1]+1):
            k = r+b
            choices = Q(comb(t[0], r)*comb(t[1], b), comb(n, k))
            rest = (t[0]-r, t[1]-b)
            row[lists((rest,)+(red,)*r+(blue,)*b)] += (-delta)**k*choices/factorial(k)
    return clean(row)


@lru_cache(None)
def change(P, l, delta):
    row = {():Q(1)}
    for t in P:
        new = defaultdict(Q)
        for u, coeff in row.items():
            for v, d in change_one(t, delta).items():
                if len(u)+len(v)<=l:
                    new[tuple(sorted(u+v))] += coeff*d
        row = clean(new)
    return row


def apply_change(row, l, delta):
    result = defaultdict(Q)
    for k, z in row.items():
        for key, c in change(k, l, delta).items():
            result[key] += z*c
    return clean(result)


def distance(row, P):
    total = dict(row)
    total[P] = total.get(P, Q(0))-1
    return sum(map(abs, total.values()))


def check(l, a, g, cap):
    assert cap<=l*l and 1<=g<a and a>=16*l*l
    delta = Q(g, a+g)
    rho = Q(l, a)
    r = 5*g*rho*rho
    vals = sorted((i, n-i) for n in range(cap+1) for i in range(n+1))
    count = 0
    old = new = Q(0)
    for P in combinations_with_replacement(vals, l):
        if sum(map(sum, P))>cap:
            continue
        row = ordered(P, a, g)
        assert row == symbol(P, a, g), P
        J = lists(P)
        col = apply_change(row, l, delta)
        assert apply_change(change(J, l, delta), l, -Q(g, a)) == {J:Q(1)}
        gap = distance(col, J)
        assert gap<=r/(1-r)<1
        old = max(old, distance(row, J))
        new = max(new, gap)
        count += 1
    print("l a g cap", l, a, g, cap, "columns", count,
          "max distance before", old, "after", new, "upper", r/(1-r))


if __name__=="__main__":
    for args in ((1,16,15,1), (2,64,7,4), (3,144,3,9), (4,256,4,4),
                 (2,64,63,2), (3,144,143,2)):
        check(*args)


    extra = 0
    for a,g,P in ((12,1,((0,0),(0,1),(1,0),(2,1),(5,5),(2,4))),
                  (8,1,((0,0),(2,0),(3,5),(0,0))),
                  (6,2,((1,5),(4,2)))):
        l = len(P)
        P = tuple(sorted(P))
        assert sum(map(sum,P))>a>=max(map(sum,P))
        row = ordered(P,a,g)
        assert row==symbol(P,a,g)
        assert distance(row,lists(P))<=Q(a+1,a-l+1)**g-1<1
        extra += 1
    print("additional columns with total transverse degree above a",extra)
