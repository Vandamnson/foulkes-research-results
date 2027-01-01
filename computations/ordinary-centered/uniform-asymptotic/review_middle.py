"""Three letters. Direct common highest and translation kernel versus signed weights.
All ranks are over Q. Tests use small capacities and an exact sufficient local
criterion from §2, with unrestricted failure examples as negative controls.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import gcd


def ordered(a):
    return a[0] >= a[1] >= a[2] >= 0


def subtract(x,y):
    return tuple(a-b for a,b in zip(x,y))


def nullity(terms, lo, hi):
    pivots = {}
    for term in terms:
        col = Counter()
        for site,row in enumerate(term):
            for move in range(5):
                # translations in three variables and two simple raising operators
                src = move if move < 3 else move-2
                if not row[src] or (move < 3 and not lo < sum(row) <= hi):
                    continue
                new = list(row)
                new[src] -= 1
                if move >= 3:
                    new[src-1] += 1
                target = tuple(sorted(term[:site]+(tuple(new),)+term[site+1:]))
                col[move,target] += row[src]
        while col:
            key = max(col)
            if key not in pivots:
                pivots[key] = dict(col)
                break
            y = pivots[key]
            a,b = col[key],y[key]
            h = gcd(a,b)
            a,b = a//h,b//h
            col = {i:z for i in col.keys() | y.keys()
                   if (z:=b*col.get(i,0)-a*y.get(i,0))}
    return len(terms)-len(pivots)


def euler(mu, spaces):
    ans = 0
    center = tuple(x+y for x,y in zip(mu,(2,1,0)))
    for perm in permutations((2,1,0)):
        sign = (-1)**sum(a < b for i,a in enumerate(perm) for b in perm[i+1:])
        for v in product((0,1),repeat=3):
            w = subtract(subtract(center,perm),v)
            ans += sign*(-1)**sum(v)*len(spaces.get(w,()))
    return ans


@lru_cache(None)
def ancestors(mu, counts):
    if not counts:
        return {mu}
    r = counts[0]
    out = set()
    for x in range(mu[1],mu[0]+1):
        for y in range(mu[2],mu[1]+1):
            z = sum(mu)-r-x-y
            if 0 <= z <= mu[2]:
                out.update(ancestors((x,y,z),counts[1:]))
    return out


@lru_cache(None)
def supported(rho, caps):
    # Remove a vertical strip first. A degree list for the remaining
    # horizontal strips can be chosen subject to the individual caps.
    for v in product((0,1),repeat=3):
        theta = subtract(rho,v)
        if not ordered(theta):
            continue
        for deg in product(*(range(t+1) for t in caps)):
            if sum(deg)==sum(theta) and (0,0,0) in ancestors(theta,deg):
                return True
    return False


def safe(n,lo,hi,out,mu):
    t = n-len(out)
    for rho in ancestors(mu,out):
        for s in range(t+1):
            caps = (lo-1,)*s + (hi,)*(t-s)
            if sum(caps)-sum(rho) < rho[0] and supported(rho,caps):
                return False
    return True


def trial(n,c):
    atoms = sorted(x for x in product(range(c+1),repeat=3) if sum(x)<=c)
    basis = defaultdict(list)
    for term in combinations_with_replacement(atoms,n):
        wt = tuple(map(sum,zip(*term)))
        if sum(wt)<=9:
            basis[wt].append(term)
    mus = [w for w in sorted(basis) if ordered(w) and n*c >= sum(w)+w[0]]
    counts = Counter()
    true = {}
    for mu in mus:
        true[mu] = nullity(basis[mu],0,c)
        assert true[mu] == euler(mu,basis)
        counts["full"] += 1
    for lo in range(1,c+1):
        for hi in range(lo,c+1):
            parts = defaultdict(lambda:defaultdict(list))
            for w,family in basis.items():
                for term in family:
                    out = tuple(sorted(sum(v) for v in term if not lo <= sum(v) <= hi))
                    parts[out][w].append(term)
            for mu in mus:
                signed = kernel = 0
                fitted = True
                for out,spaces in parts.items():
                    value = euler(mu,spaces)
                    signed += value
                    dim = nullity(spaces.get(mu,()),lo,hi)
                    kernel += dim
                    if safe(n,lo,hi,out,mu):
                        counts["certified"] += 1
                        counts["certified positive"] += dim>0
                        counts["positive with spectator"] += dim>0 and any(out)
                        assert value == dim
                    else:
                        fitted = False
                        counts["negative controls"] += value != dim
                assert signed == true[mu]
                if fitted:
                    assert kernel == signed
                counts["decompositions"] += 1
    print(n,c,dict(counts),flush=True)
    return counts


if __name__=="__main__":
    total = Counter()
    for n,c in [(3,2),(3,3),(3,4),(4,2),(4,3),(4,4)]:
        total.update(trial(n,c))
    assert total["positive with spectator"]>0 and total["negative controls"]>0
    print("total", dict(total))
