"""Simultaneous queries in initial minors and the Weyl dimension cost."""
from fractions import Fraction as F
from functools import cache
from itertools import permutations, product, combinations
from math import prod
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"grouped-slots"))
from matrices import P, rank
from dimensions import dim


def det(mat):
    a = [row[:] for row in mat]
    result = 1
    for i in range(len(a)):
        j = next((j for j in range(i,len(a)) if a[j][i]%P), None)
        if j is None:
            return 0
        if j != i:
            result *= -1
            a[i],a[j] = a[j],a[i]
        result = result*a[i][i]%P
        inv = pow(a[i][i],-1,P)
        for j in range(i+1,len(a)):
            c = a[j][i]*inv%P
            for k in range(i,len(a)):
                a[j][k] = (a[j][k]-c*a[i][k])%P
    return result


def test(seed):
    rng = Random(seed)
    words = [((1,0),(0,1),(1,1)), ((0,0),(0,1)), ((0,1),(1,0),(0,0))]
    g, q = 3,2
    perms = list(product(*(permutations(range(len(v))) for v in words)))
    steps = []
    for j in range(q):
        counts = [2*sum(x[j] for x in group) for group in words]
        for k in range(max(counts)):
            on = tuple(r for r in range(g) if counts[r] > k)
            steps.append((j,k,on,rng.randint(8,11)))
    if sum(t[3] for t in steps)%2:
        j,k,on,h = steps[-1]
        steps[-1] = j,k,on,h+1
    pools = {}
    x = []
    for j,k,on,h in steps:
        if (j,on) in pools:
            continue
        pools[j,on] = []
        for _ in range(13):
            col = [1,len(x)+1]+[rng.randrange(2,P) for _ in range(10)]
            for r in on:
                col[2+q*r+j] = 0
            pools[j,on].append(len(x))
            x.append(col)
    labels = {}
    s = 7+seed
    for r,group in enumerate(words):
        for i,w in enumerate(group):
            labels[r,i] = len(x)
            col = [1,300+r]+[0]*(q*g)+[rng.randrange(2,P) for _ in range(4)]
            for j in range(q):
                col[2+q*r+j] = pow(s,2-w[j],P)
            x.append(col)

    @cache
    def minor(I):
        return det([[x[i][r] for i in I] for r in range(len(I))])

    mat, losses = [], set()
    for requested in perms:
        row = []
        for actual in perms:
            val = 1
            power = 0
            for j,k,on,h in steps:
                picked = []
                for r in on:
                    pairs = [t for t,i in enumerate(requested[r]) for _ in range(2*words[r][i][j])]
                    i = actual[r][pairs[k]]
                    picked.append(labels[r,i])
                    power += 2-words[r][i][j]
                pool = pools[j,on]
                slots = tuple(picked+[pool[(k+t)%len(pool)] for t in range(h-len(picked))])
                assert len(set(slots)) == h
                val = val*minor(slots)%P
            loss = sum((words[r][i][j]-words[r][k][j])**2 for r in range(g)
                       for i,k in zip(requested[r],actual[r]) for j in range(q))
            assert loss == power-sum(2*z*(2-z) for group in words for w in group for z in w)
            assert (loss == 0) == (actual == requested)
            assert val
            losses.add(loss)
            row.append(val)
        mat.append(row)
    assert rank(mat) == len(perms) == 72
    assert {len(t[2]) for t in steps} == {1,2,3}
    return minor.cache_info().misses, max(losses)


def charges():
    rng = Random(5551)
    checks = ties = 0
    for a in range(5,21):
        n = 4*a-2
        for _ in range(14):
            nu = sorted((rng.randint(0,3*a) for _ in range(a-2)), reverse=True)
            nu[0] = max(nu[0],a)
            row = nu+[0]*(n-len(nu))
            block = list(range(a//2+1,a+1))
            cost = {}
            for pos in block:
                cost[pos] = sum(F(1,row[i]-row[j]+j-i)
                                for i,j in combinations(range(n),2)
                                if row[i]>=pos>row[j])
            assert sum(cost.values()) <= n*sum(2*v>=a for v in nu)
            keep = [pos for pos in block if pos%2 == a%2]
            cut = [v-sum(t<=v for t in keep) for v in row]
            ratio = F(1)
            sum_x = F(0)
            for i,j in combinations(range(n),2):
                x = F(row[i]-row[j]-cut[i]+cut[j],row[i]-row[j]+j-i)
                assert 0 <= x <= F(1,2)
                sum_x += x
                ratio *= 1-x
                ties += (row[i] == row[j] > 0)
            assert sum_x == sum(cost[t] for t in keep)
            assert ratio == F(dim(cut,n),dim(nu,n))
            checks += 1
    print("Exact ratios after nonadjacent column deletions, positive tied pairs",checks,ties)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    results = [test(seed) for seed in range(10)]
    print("Three batches, one to three active, matrices of rank 72 mod",P,len(results))
    print("Distinct minors per run", [x for x,y in results], "largest squared distance",max(y for x,y in results))
    charges()
