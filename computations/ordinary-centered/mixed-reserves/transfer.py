"""Ranks of simultaneous transfers on symmetric groups of monomials.

Rows and columns use coinvariants (isomorphic to invariants in characteristic
zero). Each site also carries a freely permuted basis tag. This models
spectator factors such as h_i(X). A full modular rank certifies full
characteristic-zero rank for this integral matrix.
"""
from collections import Counter
from itertools import combinations_with_replacement, product

PRIME = 1000003


def powers(n,m):
    if n==1:
        yield (m,)
    else:
        for a in range(m+1):
            for tail in powers(n-1,m-a):
                yield (a,)+tail


def basis(n,marks,tags,grouped):
    groups = sorted(Counter(marks).items()) if grouped else [(m,1) for m in marks]
    for choices in product(*(combinations_with_replacement(
            product(range(tags),powers(n,m)),e) for m,e in groups)):
        yield tuple(pair for group in choices for pair in group)


def change(t,j,delta):
    return t[:j]+(t[j]+delta,)+t[j+1:]


def column(n,source,z,grouped,reverse=False):
    initial = source+((0,(0,)*n),)
    terms = Counter({initial:1})
    indices = [i for i,(tag,v) in enumerate(source) if sum(v)>z+1]
    for i in indices[::-1] if reverse else indices:
        for _ in range(2):
            nxt = Counter()
            for state,value in terms.items():
                tag,v = state[i]
                u = state[-1][1]
                for j,d in enumerate(v):
                    if d:
                        row = list(state)
                        row[i] = tag,change(v,j,-1)
                        row[-1] = 0,change(u,j,1)
                        nxt[tuple(row)] += value*d
            terms = nxt
    out = Counter()
    for key,value in terms.items():
        if grouped:
            key = tuple(sorted(key[:-1],key=lambda x:(sum(x[1]),x)))+key[-1:]
        out[key] += value
    return out


def insert(v,pivots):
    v = {k:t%PRIME for k,t in v.items() if t%PRIME}
    while v:
        p = min(v)
        if p not in pivots:
            mul = pow(v[p],-1,PRIME)
            pivots[p] = {k:(mul*t)%PRIME for k,t in v.items()}
            return
        t = v[p]
        for k,c in pivots[p].items():
            a = (v.get(k,0)-c*t)%PRIME
            if a:
                v[k] = a
            else:
                v.pop(k,None)


def check(n,marks,tags,grouped,z):
    E = 2*sum(m>z+1 for m in marks)
    assert E<z and not {z,z+1}.intersection(marks)
    pivots = {}
    total = 0
    for key in basis(n,marks,tags,grouped):
        v = column(n,key,z,grouped)
        assert v and v==column(n,key,z,grouped,True)
        if grouped:
            assert v==column(n,key[::-1],z,grouped)
        insert(v,pivots)
        total += 1
    print('variables',n,'marks',marks,'E',E,'tags',tags,'grouped',grouped,
          'dimension',total,'rank',len(pivots))
    assert total==len(pivots)


if __name__=='__main__':
    for params in [(2,(7,7),2,5),(2,(1,7,8),1,5),(3,(7,7),1,5),
                   (2,(9,9,9),1,7),(2,(4,7,7),1,5)]:
        n,marks,tags,z = params
        for grouped in [False,True]:
            check(n,marks,tags,grouped,z)
