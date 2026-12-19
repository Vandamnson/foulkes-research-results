"""Check the two low-degree inputs and the nonvanishing family."""
from collections import Counter
from itertools import combinations,permutations
from linear import Space,vectors
assert __debug__


def sign(pi):
    return (-1)**sum(i>j for k,i in enumerate(pi) for j in pi[k+1:])


def exterior():
    # After removal of a full column the remaining weight is (8,5,1,1).
    # Alternating on five sites requires five different monomials of degree 3.
    weights = Counter(tuple(map(sum,zip(*f))) for f in combinations(vectors(3,4),5))
    total = 0
    parts = Counter()
    for pi in permutations(range(4)):
        w = tuple(v+j-i for i,(v,j) in enumerate(zip((8,5,1,1),pi)))
        parts[sign(pi)] += weights[w]
        total += sign(pi)*weights[w]
    assert total==1
    print("Exterior check",sum(weights.values()),"subsets, positive and negative sums",parts[1],parts[-1])


def test(v,k):
    assert 0<=k<=v-1 and not k%2
    s = (v-k,)+(1,)*k
    j = 2*v-k
    c = j+2
    assert c-3-2*len(s)>=2
    space = Space(1,s,s)
    U = [0]+list(space.W)[:k]
    rows = []
    for u in U:
        rows.append([space.bracket(0,u,l) for l in space.X])
    f = {}
    for pi in permutations(range(k+1)):
        mon = [rows[i][l] for i,l in enumerate(pi)]
        mon.extend([rows[0][0]]*(v-k-1))
        key = tuple(sorted(mon))
        assert key not in f
        f[key] = sign(pi)
    assert f
    for mon in f:
        assert tuple(map(sum,zip(*mon)))==(j,0)+space.beta+s
    ops = ["R","L"]
    ops.extend(("A",0,i) for i in space.W)
    ops.extend(("A",i-1,i) for i in (*space.W,*space.X) if i not in (space.w,space.p))
    ops.extend(("C",i,l) for l in space.X for i in range(space.p))
    for op in ops:
        assert not space.act(f,op),op
    print("Witness",v,k,"terms",len(f),"equations",len(ops))


if __name__=="__main__":
    exterior()
    for v,k in [(4,0),(6,2),(8,2),(11,4),(14,4)]:
        test(v,k)
