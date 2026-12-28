"""Direct expansion of the eight ternary brackets at receiver 0.

Verify a single nonzero coefficient modulo triangle and switching
relations. All resulting binary multidegrees are at most two.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from choices import verify

SEEDS = [
    ( 4,"012 014 034 035 156 267 278 389"),
    (-4,"012 013 024 035 146 257 378 689"),
    ( 4,"012 012 034 035 146 257 378 689"),
    (-1,"012 012 034 034 156 256 378 789"),
    ( 4,"012 013 024 045 156 267 378 389"),
    ( 2,"012 012 034 046 156 257 378 389"),
    ( 2,"012 012 034 045 156 268 378 379"),
]
TARGET = ((1,2),(3,4),(5,6),(7,8))*2


def expand():
    out = defaultdict(Counter)
    for scale,word in SEEDS:
        triples = [tuple(map(int,t)) for t in word.split()]
        assert [sum(i in t for t in triples) for i in range(10)] == [4]+[3]*3+[2]*5+[1]
        fixed = [t[1:] for t in triples if 0 in t]
        parts = [t for t in triples if 0 not in t]
        assert len(parts) == len(fixed) == 4
        for choices in product(range(3),repeat=4):
            marks = tuple(sorted(t[i] for t,i in zip(parts,choices)))
            if len(set(marks)) < 4 or marks[:3] != (1,2,3):
                continue
            edges = [t[:i]+t[i+1:] for t,i in zip(parts,choices)]
            out[marks[-1]][tuple(sorted(fixed+edges))] += scale*(-1)**sum(choices)
    return out


if __name__ == "__main__":
    # First test. Four internal triples on four labels.
    internal = list(combinations(range(1,5),3))
    got = Counter()
    for indices in product(range(3),repeat=4):
        if len({t[i] for t,i in zip(internal,indices)}) == 4:
            edges = tuple(sorted(t[:i]+t[i+1:] for t,i in zip(internal,indices)))
            got[edges] += (-1)**sum(indices)
    for pairs in [((1,2),(3,4)), ((1,3),(2,4)), ((1,4),(2,3))]:
        got[pairs*2] -= 2
    from choices import polynomial, subtract
    vector = {}
    for graph,scale in got.items():
        subtract(vector, polynomial(graph), -scale)
    assert not vector
    print("internal four marks give twice the sum of the three pairings")
    out = expand()
    assert set(out) == set(range(6,10))
    print('fourth marks 4 and 5 have no assignments')
    for i,graphs in sorted(out.items()):
        if i == 9:
            graphs[TARGET] += 1
        d = verify(graphs)
        assert max(d) == 2
        print("fourth mark", i, "degrees", d, "factor", -int(i==9), "zero remainder")
