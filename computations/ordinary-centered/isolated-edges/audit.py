"""Cross-check using signed three-by-three determinants and a squarefree ring."""
from collections import Counter
from itertools import permutations
from choices import tests, coefficients, polynomial
from four import SEEDS, expand


def determinant_expansion(n, receiver, terms):
    # Rows X,Y,Z. Y_i is a variable. Elsewhere Z_i=1.
    # At the receiver use the first coordinate vector.
    total = Counter()
    for weight, triples in terms:
        state = {(0,()): weight}
        for t in triples:
            new = Counter()
            for p in permutations(range(3)):
                i,j,k = (t[q] for q in p)
                if receiver in (j,k):
                    continue
                s = (-1)**sum(b<a for pos,a in enumerate(p) for b in p[pos+1:])
                mark = 0 if i==receiver else (1<<i)
                for (mask, ys), h in state.items():
                    if not mark&mask:
                        new[mask|mark, tuple(sorted((j,)+ys))] += s*h
            state = new
        total.update(state)
    return {(tuple(i for i in range(n) if (mask>>i)&1),ys): v
            for (mask,ys),v in total.items() if v}


def binary_expansion(data):
    terms = Counter()
    for marks, graphs in data.items():
        for g, scale in graphs.items():
            for y,v in polynomial(g).items():
                terms[marks,y] += scale*v
    return {m:a for m,a in terms.items() if a}


def strict(degrees, final):
    assert len(degrees) == final
    assert all(x > i for i,x in enumerate(degrees))


if __name__ == "__main__":
    for r in range(-1,8):
        direct = determinant_expansion(8,r,tests())
        assert direct == binary_expansion(coefficients(r))
        print("receiver", r, "identical monomials",len(direct))
    seven = [(a, [tuple(map(int,t)) for t in word.split()]) for a,word in SEEDS]
    direct = determinant_expansion(10,0,seven)
    kept = {(m,y):v for (m,y),v in direct.items() if {1,2,3} <= set(m)}
    assert kept == binary_expansion({(1,2,3,i):q for i,q in expand().items()})
    print("eight triples, identical monomials after mandatory marks",len(kept))
    for D in range(2,1000):
        strict([D]*(D-1)+[D+1]*2,D+1)
        strict([D]*D+[D+1],D+1)
        strict([D]*(D-2)+[D+1]*3,D+1)
        strict([D]*(D-1)+[D+2]*3,D+2)
        strict([D]*(D-2)+[D+2]*4,D+2)
    print("strict prefixes verified for D from 2 through 999")
