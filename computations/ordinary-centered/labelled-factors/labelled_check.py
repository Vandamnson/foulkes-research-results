"""Small structural checks for Proof.md with Python 3.10 or newer."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import product, combinations, combinations_with_replacement
from math import comb, prod

PRIME = 1000003


def rank(columns):
    pivots = {}
    for col in columns:
        while col:
            k = max(col)
            if k not in pivots:
                t = pow(col[k],-1,PRIME)
                pivots[k] = {j:v*t % PRIME for j,v in col.items()}
                break
            c = col[k]
            for j,v in pivots[k].items():
                w = (col.get(j,0) - c*v) % PRIME
                if w:
                    col[j] = w
                else:
                    col.pop(j,None)
    return len(pivots)


@lru_cache(None)
def exports(s):
    out = Counter()
    for i,j in product(range(len(s)),repeat=2):
        if i != j:
            out[(s[i],s[j],s[:min(i,j)]+s[min(i,j)+1:max(i,j)]+s[max(i,j)+1:])] += 1
    return tuple(out.items())


def extraction(ss):
    out = Counter()
    for e in product(*(exports(s) for s in ss)):
        u,w,v=zip(*(x[0] for x in e))
        out[(tuple(sorted(u)),tuple(sorted(w)),v)]+=prod(x[1] for x in e)
    return out


def kernel_test(m,n):
    # A prescribed symmetric pair, all other slots labelled. Test all
    # dominant weight spaces. Letter permutations cover the other weights.
    alphabet=tuple(combinations_with_replacement(range(n),m))
    shapes=defaultdict(list)
    for a,b in combinations_with_replacement(alphabet,2):
        for rest in product(alphabet,repeat=m-2):
            ss=(a,b)+rest
            letters=sum(ss,())
            weight=tuple(letters.count(i) for i in range(n))
            if tuple(sorted(weight,reverse=True))!=weight:
                continue
            data=extraction(ss)
            data.update({(u,w,(v[1],v[0])+v[2:]):t for (u,w,v),t in data.copy().items()})
            shapes[weight].append(dict(data))
    for weight,v in shapes.items():
        assert len(v)==rank(v), (m,n,weight)
    print("two transfers, m =",m,"letters =",n,"weights =",len(shapes),
          "independent inputs =",sum(map(len,shapes.values())))


def graph_test(m,p):
    # Compute rank of the joint coefficient image in the proof of (5),
    # restricted to graph products covering at least p+1 vertices.
    edges=list(combinations(range(m),2))
    def columns():
        for choice in combinations_with_replacement(edges,p):
            if len(set(sum(choice,())))<=p:
                continue
            # e_i - e_{m-1} are coordinates of the sum-zero hyperplane.
            terms = {():1}
            for i,j in choice:
                nxt = Counter()
                for w,c in terms.items():
                    nxt[tuple(sorted(w+(i,)))] += c
                    if j!=m-1:
                        nxt[tuple(sorted(w+(j,)))] -= c
                terms = nxt
            yield {w:c%PRIME for w,c in terms.items() if c}
    count=rank(columns())
    assert count==comb(m+p-2,p)
    return count


if __name__ == "__main__":
    for m,n in [(2,2),(3,3),(4,2),(5,2)]:
        kernel_test(m,n)
    for m in range(2,7):
        print("graph ranks, m =",m,[graph_test(m,p) for p in range(1,m)])
