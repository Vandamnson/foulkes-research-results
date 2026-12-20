"""Check a full root string at the genuine singular square of order five."""
from collections import Counter
from itertools import permutations
from functools import cache
from math import comb, prod, factorial
from pathlib import Path
import sys
from staircase import split_inverse
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"tangent-transfer"))
from square import highest, linear_combination, split, reduce_column, raises


def move(F, src, dest):
    out = Counter()
    for m,c in F.items():
        for j, v in enumerate(m):
            if not v[src]:
                continue
            z = list(v)
            z[src] -= 1
            z[dest] += 1
            key = tuple(sorted(m[:j]+(tuple(z),)+m[j+1:], reverse=True))
            out[key] += v[src]*c
    return {k:v for k,v in out.items() if v}


@cache
def slices(m, reserve):
    # Only form the inverse on ordered donors compatible with the reserve.
    out = []
    for w in permutations(m):
        if any(x < y for X, Y in zip(w, reserve) for x,y in zip(X,Y)):
            continue
        nums = tuple(tuple(x-y for x,y in zip(X,Y)) for X,Y in zip(w, reserve))
        scale = prod(comb(x,y) for X,Y in zip(w, reserve) for x,y in zip(X,Y))
        out.append((nums[0].index(1),nums[1:],scale))
    return out


def coeff(F, reserve, b):
    # Keep four letters after the first-slot derivative and 4,3,2,1
    # reserved letters in the remaining slots. Use the full orbit sum
    # with repetitions, a common scale of 5! on the symmetric tensors.
    ans = Counter()
    u = (5-b, b, 0, 0)
    for m, c in F.items():
        for j, tail, z in slices(m,reserve):
            for (i, rest), v in split_inverse(u, tail).items():
                if i == j:
                    continue
                key = min(i,j), max(i,j), tuple(p for p,w in rest)
                assert all(not any(w) for p,w in rest)
                ans[key] += v*c*z*(1 if i < j else -1)
    return {k:v for k,v in ans.items() if v}


if __name__ == "__main__":
    lam = (14,7,2,2)
    n, vs = highest(5,5,lam)
    bank, ker = {}, []
    for i, f in enumerate(vs):
        b = reduce_column(bank, split(f), {i: 1})
        if b:
            ker.append(linear_combination(vs, b))
    assert n == 659 and len(vs) == 4 and len(bank) == 3
    F, = ker
    assert F and not split(F)
    assert not linear_combination([raises(m) for m in F], dict(enumerate(F.values())))
    print("type", lam, "weight", n, "highest", len(vs), "canonical rank", len(bank))
    print("monomials in square vector", len(F))
    r = ((0, 3, 1, 0), (0, 3, 0, 1), (1, 0, 1, 1), (2, 0, 0, 0), (1, 0, 0, 0))
    print("reserved exponents", r)
    G = [F]
    for j in range(1,8):
        G.append(move(G[-1],0,1))
        assert not move(G[j],2,1) and not move(G[j],3,2)
        assert G[j] and move(G[j],1,0)=={k:j*(8-j)*v for k,v in G[j-1].items()}
    assert not move(G[-1],0,1)
    print("string", len(G), "dimension tested", 56*len(G))
    values = (-13063680, -196577280, 1674639360, 1186928640, -188355870720, -122315857920)
    for j in range(6):
        # Highest line in Sym^5 times the length-eight string.
        c = [(-1)**i*comb(j,i)*factorial(7-j+i)//factorial(7-j) for i in range(j+1)]
        assert all((i+1)*c[i+1]+c[i]*(j-i)*(8-j+i)==0 for i in range(j))
        ans = linear_combination([coeff(G[j-i],r,i) for i in range(j+1)],
                                 dict(enumerate(c)))
        assert ans and ans[min(ans)] == values[j]
        print("j",j,"coordinates",len(ans), "first", (min(ans),ans[min(ans)]))
