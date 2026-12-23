"""Exact highest vectors and the two output capacities, using single-row tails."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product


@cache
def monos(j, t):
    return tuple(tuple(w.count(i) for i in range(j))
                 for w in combinations_with_replacement(range(j),t))


def words(j,c,n,h,v):
    choose = combinations if c%2 else combinations_with_replacement
    spaces = [choose([(k,x) for x in sorted(monos(j,j+k))],m) for k,m in [(-1,h),(0,n-h-v),(1,v)]]
    for a,b,d in product(*spaces):
        yield a+b+d


def rank(columns):
    basis = {}
    for col in columns:
        z = {k:Fraction(v) for k,v in col.items() if v}
        while z:
            k = min(z)
            a = z[k]
            if k not in basis:
                basis[k] = {q:v/a for q,v in z.items()}
                break
            for q,v in basis[k].items():
                z[q] = z.get(q,0)-a*v
                if not z[q]:
                    del z[q]
    return len(basis)


def add(z, eps, a, index, new, aux, key, factor):
    # Replace one site and straighten back into a symmetric or exterior basis.
    rest = a[:index]+a[index+1:]
    if eps < 0 and new in rest:
        return
    power = index + sum(v < new for v in rest)
    z[key,tuple(sorted(rest+(new,))),aux] += factor*eps**power


def change(x,i,t):
    return x[:i]+(x[i]+t,)+x[i+1:]


def matrix(j,c,a,aux):
    eps = (-1)**c
    rows = Counter()
    for l,(kind,x) in enumerate(a):
        for i in range(j-1):
            if x[i+1]:
                y = change(change(x,i,1),i+1,-1)
                add(rows,eps,a,l,(kind,y),aux,(0,i),x[i+1])
        for i in range(j):
            if kind == -1:
                add(rows,eps,a,l,(0,change(x,i,1)),aux,(-1,i),1)
            if kind == 1 and x[i]:
                add(rows,eps,a,l,(0,change(x,i,-1)),aux,(1,i),x[i])
    for i in range(j-1):
        if aux[i+1]:
            rows[(0,i),a,change(change(aux,i,1),i+1,-1)] += aux[i+1]
    return rows


def weights(a):
    return tuple(map(sum,zip(*(x for k,x in a))))


def count(j,c,n,h,v,e,t):
    # Weyl extraction with H* for A, H for B. The remaining weight
    # belongs to Sym^e H, whose weights all occur once.
    if min(h,v)<0:
        return 0
    shifts = []
    for p in permutations(range(j)):
        sign = (-1)**sum(z>q for i,z in enumerate(p) for q in p[i+1:])
        for l in range(j if t else 1):
            shifts.append((tuple(c+p[i]-i-t*(i==l) for i in range(j)), sign))
    total = 0
    for a in words(j,c,n,h,v):
        w = weights(a)
        assert sum(w)+t+e == c*j
        total += sum(s for b,s in shifts if all(u<=x for u,x in zip(w,b)))
    return total


def run(j,n,c,h,v):
    e = j*(c-n)+h-v
    assert e >= 0
    cols = []
    for a in words(j,c,n,h,v):
        aux = tuple(c-i for i in weights(a))
        assert sum(aux) == e
        if min(aux)>=0:
            cols.append(matrix(j,c,a,aux))
    def kernel(which):
        return len(cols)-rank(({k:v for k,v in z.items() if k[0][0] in which} for z in cols))
    initial = kernel([0])
    loss_a = initial-kernel([0,-1])
    loss_b = initial-kernel([0,1])
    final = kernel([0,-1,1])
    assert initial == count(j,c,n,h,v,e,0)
    cap_a = count(j,c,n,h-1,v,e,-1)
    cap_b = count(j,c,n,h,v-1,e,1)
    assert 0 <= loss_a <= cap_a and 0 <= loss_b <= cap_b
    assert initial-cap_a-cap_b <= initial-loss_a-loss_b <= final <= initial
    print(j,n,c,h,v,e,len(cols),initial,loss_a,cap_a,loss_b,cap_b,final)
    return initial,loss_a,loss_b,final


if __name__ == "__main__":
    print("j n c h v e weight-space initial A-loss A-cap B-loss B-cap surviving")
    results = []
    for j,n,c in [(2,4,7),(2,5,8),(2,6,9),(2,7,10),(3,3,4),(3,4,5),(3,4,4),(3,5,5)]:
        for h,v in [(1,1),(2,0),(0,2)]:
            if j*(c-n)+h >= v:
                results.append(run(j,n,c,h,v))
    assert all(sum(row)>0 for row in zip(*results))
