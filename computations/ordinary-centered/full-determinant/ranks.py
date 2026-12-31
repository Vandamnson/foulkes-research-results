"""Exact highest-weight ranks for the adjacent transfer, including small kernels."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import gcd, lcm
from characters import compositions, blocks


def change_site(site, h, k=None):
    r = list(site)
    r[h] -= 1
    if k is not None:
        r[k] += 1
    return tuple(r)


def weight_basis(n,d,lam):
    mon = [v for v in compositions(d,len(lam)) if all(x<=b for x,b in zip(v,lam))]
    return [r for r in combinations_with_replacement(mon,n) if tuple(map(sum,zip(*r)))==lam]


def equations(rows):
    eq = defaultdict(Counter)
    for j, row in enumerate(rows):
        for i, u in enumerate(row):
            for l in range(1,len(u)):
                if u[l]:
                    v = change_site(u,l,l-1)
                    result = tuple(sorted((*row[:i],v,*row[i+1:])))
                    eq[l,result][j] += u[l]
    return [dict(c) for c in eq.values()]


def null_basis(n, rows):
    """Sparse integer elimination using shortest available equations."""
    incidence = [set() for _ in range(n)]
    for k, f in enumerate(rows):
        for i in f:
            incidence[i].add(k)
    done = []
    cols = set(range(n))
    while True:
        k = min((k for k,r in enumerate(rows) if r),
                key=lambda k:len(rows[k]), default=None)
        if k is None:
            break
        pivot, rows[k] = rows[k], {}
        i = min(pivot, key=lambda i:(len(incidence[i]), i))
        done.append((i, pivot))
        cols.remove(i)
        for u in pivot:
            incidence[u].remove(k)
        for l in sorted(incidence[i]):
            old = rows[l]
            for j in old:
                incidence[j].remove(l)
            a, b = pivot[i], old[i]
            raw = {j: a*old.get(j,0)-b*pivot.get(j,0) for j in old.keys() | pivot.keys()}
            z = gcd(*raw.values())
            rows[l] = {j:c//z for j,c in raw.items() if c}
            for j in rows[l]:
                incidence[j].add(l)
    basis = []
    for f in sorted(cols):
        v = {f:Fraction(1)}
        for i, row in reversed(done):
            c = -sum(v.get(j,0)*w for j,w in row.items())
            if c:
                v[i] = Fraction(c,row[i])
        z = lcm(*(x.denominator for x in v.values()))
        basis.append({i:int(z*x) for i,x in v.items()})
    return basis


def image(row):
    choices = [[(j,x,change_site(u,j)) for j,x in enumerate(u) if x] for u in row]
    result = Counter()
    for selected in product(*choices):
        c = 1
        donor = [0]*len(row[0])
        out = []
        for j,x,v in selected:
            c *= x
            donor[j] += 1
            out.append(v)
        result[tuple(sorted((*out,tuple(donor))))] += c
    return result


def check(a,lam,show=True):
    source = weight_basis(a,a+1,lam)
    eq = equations(source)
    highest = null_basis(len(source),eq.copy())
    for v in highest:
        assert all(sum(v.get(i,0)*c for i,c in row.items())==0 for row in eq)
    inc = defaultdict(Counter)
    for i, v in enumerate(highest):
        for j,x in v.items():
            inc[j][i] = x
    result = defaultdict(Counter)
    for j, col in inc.items():
        for row, y in image(source[j]).items():
            for i, x in col.items():
                result[row][i] += x*y
    vals = [{j:x for j,x in row.items() if x} for row in result.values()]
    nullity = len(null_basis(len(highest),vals))
    rank = len(highest)-nullity
    if show:
        print('a',a,'shape',lam,'weight dimension',len(source),
              'source',len(highest),'rank',rank,'kernel',nullity)
    return len(highest),rank


def main():
    assert check(3,(8,4))==(1,0)
    assert check(5,(22,6,2))==(6,6)
    assert check(5,(12,12,6))==(5,4)
    for a, d in ((2,2),(3,3),(4,3),(5,2),(6,2)):
        count = Counter()
        for lam,s,t,c in blocks(a,d):
            n, r = check(a,lam,show=False)
            assert n==s and 0<=s-r<=c.get(1,0) and 0<=t-r<=c.get(2,0)
            count['shapes'] += 1
            if r<s:
                count['positive kernel'] += 1
        print('a',a,'height at most',d,dict(sorted(count.items())))


if __name__=='__main__':
    main()
