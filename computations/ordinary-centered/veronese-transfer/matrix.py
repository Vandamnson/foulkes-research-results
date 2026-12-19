"""Lift sparse scalar matrices and predict every tested rank by inclusion of profiles."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from random import Random
from operators import change, compositions, rank, vectors


def subsets(word):
    if not word:
        yield ()
        return
    v, n = word[0], word.count(word[0])
    for tail in subsets(word[n:]):
        for j in range(n+1):
            yield (v,)*j+tail


def minus(a,b):
    y = list(a)
    for s in b:
        y.remove(s)
    return tuple(y)


@cache
def weight_space(w,word):
    return tuple((x,v) for x,v in vectors(sum(w)-sum(word),len(word),3,w)
                 if tuple(sorted(map(sum,v)))==word)


@cache
def primitive(w,word):
    dim = len(weight_space(w,word))-sum(primitive(w,m) for m in subsets(word)
                                         if m!=word)
    assert dim >= 0
    return dim


def compare(w,inputs,targets,edges):
    def columns():
        for j,a in enumerate(inputs):
            for x in weight_space(w,a):
                col = {}
                for k,b in enumerate(targets):
                    c = edges.get((k,j))
                    if c:
                        for y,coef in change({minus(b,a):c},{x:1}).items():
                            col[k,y] = coef
                yield col
    direct = rank(columns())
    expected = full = 0
    for gamma in set(m for a in inputs for m in subsets(a)):
        selected = [j for j,a in enumerate(inputs) if gamma in subsets(a)]
        r = rank({k:v for (k,l),v in edges.items() if j==l} for j in selected)
        expected += primitive(w,gamma)*r
        if not gamma:
            full = r==len(inputs)
    assert expected == direct,(w,expected,direct,inputs,targets,edges)
    return direct,full


def test(dim, d, bound, donor):
    rng = Random(103+dim)
    profiles = [v for j in range(6) for v in combinations_with_replacement((1,2,3),j)
                if sum(v)<=d-donor]
    choices = [v for v in profiles if len(v)<=bound]
    trials = full = checked = below = ranks = 0
    for i in range(50):
        inputs = rng.sample(choices,5)
        targets = sorted(set(rng.sample(profiles,7)+[rng.choice(
            [v for v in profiles if a in subsets(v)]) for a in inputs]))
        # Duplicate a column in a third of the trials.
        if i%3==0:
            inputs[-1] = inputs[0]
        edges = {(k,j):rng.choice((-1,1,2)) for k,b in enumerate(targets)
                 for j,a in enumerate(inputs) if a in subsets(b)}
        if i%3==0:
            for k in range(len(targets)):
                if (k,0) in edges:
                    edges[k,len(inputs)-1] = edges[k,0]
        isfull = None
        for w in compositions(d,dim):
            if tuple(sorted(w,reverse=True))!=w:
                continue
            if donor < bound and d-w[0] > donor:
                continue
            r,safe = compare(w,inputs,targets,edges)
            assert isfull in (None,safe)
            isfull = safe
            checked += 1
            ranks += r
        trials += 1
        full += bool(isfull)
        below += any(d-sum(v)<len(v) for v in targets)
    print("dimension",dim,"bound",bound,"donor minimum",donor,"matrices",trials,"scalar injections",full,
          "matrices with long targets",below,"weight checks",checked,"rank sum",ranks)


if __name__ == "__main__":
    test(2,11,3,3)
    test(3,8,2,2)
    test(2,10,4,2)
    test(3,10,4,2)
