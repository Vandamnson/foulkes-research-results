"""Keep constant sites in the translation equations. Check both filtrations."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"singleton-angles"))
from angles import rank, transfer, weight_basis, accumulate

assert __debug__


def derivative(mon):
    col = Counter()
    for slot, mult in Counter(mon).items():
        rest = list(mon)
        rest.remove(slot)
        for j, n in enumerate(slot):
            if n:
                new = list(slot)
                new[j] -= 1
                end = tuple(sorted(rest+[tuple(new)]))
                col[j,end] += n*mult
    return col


def occupancy(mon):
    return sum(sum(v) > 0 for v in mon)


def recover(s, c, dim):
    letters = [m for m in product(range(c+1), repeat=dim) if sum(m) <= c]
    strata = defaultdict(lambda: defaultdict(list))
    for mon in combinations_with_replacement(letters,s):
        weight = tuple(map(sum,zip(*mon)))
        if tuple(sorted(weight)) != weight:
            continue
        col = derivative(mon)
        strata[weight][occupancy(mon)].append((any(sum(x)==1 for x in mon), col))
    counts = Counter()
    for weight, levels in sorted(strata.items()):
        lower = []
        for j, block in sorted(levels.items()):
            lower.extend(block)
            linear = [col for present,col in lower if present]
            # If every no-linear coefficient is zero, translation forces zero.
            assert rank(linear) == len(linear)
            full = [col for _,col in lower]
            dim_kernel = len(full)-rank(full)
            upper = len(full)-len(linear)
            assert dim_kernel <= upper
            counts.update(cuts=1, kernel=dim_kernel, without_linear=upper,
                          tested_columns=len(linear))
            for k, higher in sorted(levels.items()):
                if k <= j:
                    continue
                top = [{(l,m):v for (l,m),v in col.items() if occupancy(m)==k}
                       for _,col in higher]
                full.extend(col for _,col in higher)
                upper += len(top)-rank(top)
                actual = len(full)-rank(full)
                assert actual <= upper
                counts.update(extensions=1, strict=int(actual < upper))
    assert min(counts.values()) > 0
    print(f"sites={s}, cap={c}, letters={dim}",dict(counts))


def opposite(i, profile, dim):
    """Check the commuting transfers to repeated symmetric slots."""
    assert i-len(profile) > max(profile)
    source = (i,*profile)
    total = sum(source)
    count = 0
    for wt in combinations_with_replacement(range(total+1),dim):
        if sum(wt) != total:
            continue
        orbit = defaultdict(dict)
        for m in weight_basis(source,wt):
            orbit[tuple(sorted(m[1:]))][m] = 1
        images = []
        for v in orbit.values():
            w = v
            for slot in range(1,len(source)):
                w = transfer(w,slot,0,1)
            back = v
            for slot in reversed(range(1,len(source))):
                back = transfer(back,slot,0,1)
            assert back == w
            # Forget the labels again.
            sym = {}
            for m,c in w.items():
                assert tuple(map(sum,m)) == (i-len(profile),*(x+1 for x in profile))
                accumulate(sym,{(m[0],tuple(sorted(m[1:]))):c},1)
            images.append(sym)
        assert rank(images) == len(orbit)
        count += len(orbit)
    print("Opposite step",source,"letters",dim,"independent columns",count)


if __name__ == "__main__":
    for case in [(4,3,2),(5,3,2),(4,4,2),(3,3,3),(4,2,3)]:
        recover(*case)
    for case in [(8,(2,2,3),2),(9,(2,2,2,3),2),(7,(2,2),3),(8,(2,3),3)]:
        opposite(*case)
