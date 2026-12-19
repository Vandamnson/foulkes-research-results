"""Expand the proposed maps on the complete monomial spaces with one
primed letter per alphabet. Average over the sign placements by summing.
"""
from collections import Counter, defaultdict
from functools import cache
from math import comb
from reduced import labels, reduced
assert __debug__


def W(z):
    return (2,0,z,0,0)


def Q(sign, x):
    return (0,1,0,x,3*sign)


def P(sign):
    return (1,1,0,0,2*sign)


def assignment(label):
    cost,s,t,(z,x),bias = label
    if s == t and not (z or x):
        s += 1
        t += 1
    return (s,t,z,x,bias)


def multiply(a, b):
    out = Counter()
    for m,c in a.items():
        for n,d in b.items():
            out[tuple(sorted(m+n))] += c*d
    return {m:c for m,c in out.items() if c}


@cache
def lift_factor(mode):
    s,t,z,x,bias = mode
    if mode == W(2):
        return {0: {(W(0),W(2)):1,(W(1),W(1)):-1}}
    if mode == Q(-1,1):
        return {0: {(Q(1,0),Q(-1,1)):1,(Q(1,1),Q(-1,0)):-1}}
    # Keys before re-inserting the bracket are the number of its retained
    # primed positions and the scalar generators produced by (8) and (10).
    fixed = {(0, ()):1}
    for count in [2]*(z//2)+[1]*(z%2):
        out = Counter()
        for (i,mon),c in fixed.items():
            for j in range(count+1):
                out[i+count-j,mon+(W(j),)] += c*(-1)**j*comb(count,j)
        fixed = out
    out = defaultdict(Counter)
    for p in range(x+1):
        for i in range(p+1):
            for j in range(x-p+1):
                coef = comb(x,p)*comb(p,i)*comb(x-p,j)*(-1)**(i+j)
                q = (Q(1,0),)*(p-i)+(Q(1,1),)*i+(Q(-1,0),)*(x-p-j)+(Q(-1,1),)*j
                for (kept,mon),c in fixed.items():
                    b = (s,t,kept,x-i-j,bias)
                    out[p][tuple(sorted(mon+q+(b,)))] += coef*c
    return out


def raised(poly, index):
    out = Counter()
    for mon,coeff in poly.items():
        for v, mult in Counter(mon).items():
            if v[index]:
                new = list(mon)
                new.remove(v)
                smaller = list(v)
                smaller[index] -= 1
                new.append(tuple(smaller))
                out[tuple(sorted(new))] += mult*coeff*v[index]
    return any(out.values())


def swap(mon):
    return tuple(sorted((s,t,z,x,-bias) for s,t,z,x,bias in mon))


def count(mon):
    return mon.count(W(2))+mon.count(Q(-1,1))


def slice_survives(mon):
    return not (W(1) in mon or Q(1,1) in mon or P(-1) in mon)


def check(L,e,i,mon,seen):
    v = 2*L+11
    h = v+e-2
    S,T,r,u,D = [sum(m[j] for m in mon) for j in range(5)]
    m = sum((s[2]+1)//2 for s in mon)
    q = mon.count(Q(-1,1))
    delta = D+3*q
    assert S+2*m <= 2*L and T+u <= 2*L and abs(delta) <= 3*(2*L-T-q)
    p, = [j for j in range(1,7) if (h-S-j)%2 == 0 and (delta+2*j+e-2*i)%3 == 0]
    n = v-T-p-q
    diff = -(delta+2*p+e-2*i)//3
    assert (n+diff)%2 == 0 and n >= abs(diff) and n >= u-q
    plus,minus = (n+diff)//2,(n-diff)//2
    k = min(u-q,plus)
    a = (h-S-2*m-p)//2
    assert a >= 0
    padding = (W(0),)*a+(P(1),)*p+(Q(1,0),)*(plus-k)+(Q(-1,0),)*(minus-u+q+k)
    terms = {0:{():1}}
    for mode in mon:
        temp = defaultdict(Counter)
        for j,data in lift_factor(mode).items():
            for l,previous in terms.items():
                if j+l <= k:
                    temp[j+l].update(multiply(previous,data))
        terms = temp
    f = {tuple(sorted(key+padding)):c for key,c in terms[k].items() if c}
    assert not raised(f,2) and not raised(f,3)
    survivors = {}
    for key,c in f.items():
        assert [sum(col) for col in zip(*key)] == [h,v,r,u,2*i-e]
        assert P(1) in key and not slice_survives(swap(key))
        if slice_survives(key):
            assert count(key) >= count(mon)
            if count(key) == count(mon):
                survivors[key] = c
    expected = tuple(sorted(mon+(P(1),)*p+(W(0),)*(a+m)+(Q(1,0),)*(q+plus)+(Q(-1,0),)*minus))
    assert survivors == {expected:comb(u-q,k)}
    assert (expected,i) not in seen
    seen.add((expected,i))
    return r,u,len(f)


def trial(L, e):
    gens = sorted(labels(1,1,L))
    assert len(gens) == len(set(map(assignment,gens)))
    seen = set()
    totals = Counter()
    terms = 0

    def visit(rem, start, mon):
        nonlocal terms
        for i in range(e+1):
            if rem >= i and (rem-i)%2 == 0:
                r,u,n = check(L,e,i,mon,seen)
                totals[r,u] += 1
                terms += n
        for j in range(start,len(gens)):
            k = gens[j][0]
            if k > rem:
                break
            visit(rem-k,j,mon+(assignment(gens[j]),))

    visit(L,0,())
    for r in range(L+1):
        for u in range(L-r+1):
            assert totals[r,u] == reduced(e,L,(r,),(u,))
    print(f"L={L} e={e} inputs={len(seen)} expanded terms={terms} nonzero spaces={len(totals)}")


if __name__ == "__main__":
    for L in (2,4,6,8):
        for e in (0,1,2):
            trial(L,e)
