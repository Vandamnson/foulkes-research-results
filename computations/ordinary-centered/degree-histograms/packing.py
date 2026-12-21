"""Check the group split and the two ways of restoring the highest type."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement as choose, permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import normal, orbits, partitions


def schur(lam, coeff):
    # Weyl antisymmetrization by weight, allowing zero final parts.
    n = len(lam)
    ans = 0
    for sigma in permutations(range(n)):
        w = tuple(lam[j]+sigma[j]-j for j in range(n))
        if min(w) >= 0:
            inv = sum(i > j for i,j in combinations(sigma,2))
            ans += (-1)**inv*coeff(w)
    assert ans >= 0
    return ans


@cache
def group(c,k,w):
    # k=-1 leaves the degree free. Empty sites are allowed.
    if k >= 0 and sum(w) != c*k:
        return 0
    if not k:
        return 1
    if k < 0:
        return sum(orbits(normal(w),1,max(1,sum(w)))[:c+1])
    v = orbits(normal(w),k,k)
    return v[c] if c < len(v) else 0


@cache
def tensor(groups, w):
    if not groups:
        return int(not sum(w))
    c,k = groups[0]
    if len(groups)==1:
        return group(c,k,w)
    return sum(mult*tensor(groups[1:],tuple(a-b for a,b in zip(w,v)))
               for v in product(*(range(i+1) for i in w))
               if (mult:=group(c,k,v)))


def highest(groups, lam):
    return schur(lam,lambda w: tensor(tuple(sorted(groups)),w))


def check_freeing():
    seen = pos = strict = 0
    for groups in [((2,1),(2,1)), ((2,2),(1,2),(2,1)), ((1,0),(3,2),(1,3)),
                   ((2,3),(1,1),(1,2)), ((2,2),(2,2),(1,2))]:
        d = sum(c*k for c,k in groups)
        for nu in partitions(d,3):
            lam = nu+(0,)*(3-len(nu))
            source = highest(groups,lam)
            for pivot in range(len(groups)):
                rest = [c-(i==pivot) for i,(c,k) in enumerate(groups)]
                rest = [c for c in rest if c]
                free = highest([(c,-1) for c in rest],lam[1:])
                split = highest([(1,-1)]*sum(rest),lam[1:])
                assert source <= free <= split
                seen += 1
                pos += source > 0
                strict += split > free > source > 0
    print("Freeing and splitting, positive inputs, both bounds strict at positive input",seen,pos,strict)


def check_pieri():
    # Given x groups, sum over ALL y multisets within each. Compare with
    # the y-highest multiplicity after tensoring with a pure factor.
    seen = positive = loss = 0
    for ns in [(1,1),(2,1),(2,2),(3,1),(2,1,1)]:
        groups = [(c,-1) for c in ns]
        for d,j in product(range(5),range(5)):
            for size in range(1,6):
                for tau in partitions(size,2,min(size,d+j)) if d+j else []:
                    t = tau+(0,)*(2-len(tau))
                    total = 0
                    for words in product(*(choose(range(j+1),c) for c in ns)):
                        if sum(map(sum,words)) == j:
                            split = [(c,-1) for word in words for c in Counter(word).values()]
                            total += highest(split,t)
                    raw = schur(t,lambda w: tensor(tuple(sorted(groups)),(j,)+w))
                    assert raw == total
                    restored = highest(groups+[(1,d)],(d+j,)+t)
                    assert restored <= raw
                    if d >= t[0]:
                        assert restored == raw
                        seen += 1
                        positive += raw > 0
                    else:
                        loss += restored < raw
    assert loss
    print("Restoration identities, positive, strict losses when the size condition is dropped",
          seen,positive,loss)


def check_labels():
    # Small distinct alphabets for the packing substep, separated sites
    # chosen by unordered sets. Collisions of exponents within x are allowed.
    common = [(4,0),(4,0),(5,0),(1,1),(3,1),(1,2)]
    ranks = {0:0,1:1,2:2}
    fixed = [(1+i//4,4*ranks[k]+i%4) for i,k in common]
    assert len(set(fixed))==len(set(common))
    pool = list(product(range(1,5),range(12,17)))
    saved = set()
    fibers = Counter()
    for chosen in combinations(pool,4):
        code = tuple(sorted(fixed+list(chosen)))
        i,j = map(sum,zip(*code))
        marker = 110-i
        d = 200-j
        assert marker > max(x for x,y in code) and d>100
        fiber = (marker, d, tuple(x for x,y in code))
        fibers[fiber] += 1
        assert (fiber,code) not in saved
        saved.add((fiber,code))
        assert tuple(sorted((Counter(code)-Counter(fixed)).elements())) == chosen
    print("Recovered encodings, shared outer data, largest additive family",len(saved),len(fibers),max(fibers.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check_freeing()
    check_pieri()
    check_labels()
