"""Exact ranks by differentiation of monomials."""
from collections import Counter
from functools import cache
from itertools import product, combinations_with_replacement
from math import gcd


@cache
def mons(x,k):
    if k==1:
        return ((x,),)
    return tuple((i,)+u for i in range(x+1) for u in mons(x-i,k-1))


def basis(n, groups, alpha, k):
    d = [x-sum(q*w[j] for q,w in zip(alpha,groups)) for j,x in enumerate(n)]
    assert min(d)>=0
    sites = [combinations_with_replacement(mons(sum(w),k),r)
             for w,r in zip(groups,alpha)]
    return product(product(*(mons(x,k) for x in d)), product(*sites))


def change(x,j,v):
    return x[:j]+(x[j]+v,)+x[j+1:]


def hit(key, l, w):
    donors,blocks = key
    terms = {(donors,(0,)*len(donors[0])):1}
    for j,r in enumerate(w):
        for _ in range(r):
            fresh = Counter()
            for (a,u),scale in terms.items():
                for v,b in enumerate(a[j]):
                    if b:
                        d = a[:j]+(change(a[j],v,-1),)+a[j+1:]
                        fresh[d,change(u,v,1)] += scale*b
            terms = fresh
    return {(a,blocks[:l]+(tuple(sorted(blocks[l]+(u,))),)+blocks[l+1:]):scale
             for (a,u),scale in terms.items()}


def move(key, groups, alpha, beta):
    col = {key:1}
    for l,(r,s,w) in enumerate(zip(alpha,beta,groups)):
        assert r <= s
        for _ in range(s-r):
            new = Counter()
            for a,v in col.items():
                for b,t in hit(a,l,w).items():
                    new[b] += v*t
            col = new
    return col


def rank(columns):
    # Fraction-free column elimination, dividing out the gcd.
    pivot = {}
    for w in columns:
        while w:
            p = min(w)
            if p not in pivot:
                pivot[p] = w
                break
            y = pivot[p]
            h,b = y[p],w[p]
            u = {j:z for j in y.keys() | w.keys() if (z:=h*w.get(j,0)-b*y.get(j,0))}
            g = gcd(*u.values())
            w = {j:x//g for j,x in u.items()}
    return len(pivot)


def system(n, groups, inputs, outputs, matrix, k=2):
    table = {}
    for i,alpha in enumerate(inputs):
        for key in basis(n, groups, alpha, k):
            donors,blocks = key
            weight = tuple(map(sum,zip(*donors,*(v for group in blocks for v in group))))
            col = {}
            for j,beta in enumerate(outputs):
                scale = matrix[j][i]
                if scale:
                    for b,x in move(key, groups, alpha, beta).items():
                        col[j,b] = x*scale
            table.setdefault(weight,[]).append(col)
    return sum(map(len,table.values())),sum(map(rank,table.values()))


def one(t,r,g,k,d):
    n = tuple(b+g+r for b in d)
    return system(n, [(1,)*t], [(r,)], [(g+r,)], [[1]], k)


def test():
    count = total = 0
    for t,r,g,k in product(range(1,4),range(3),range(1,4),(2,3)):
        if k==3 and t==3 and (r or g>1):
            continue
        for d in sorted({(r+t-1,)*t, tuple(range(r,r+t))}):
            m,z = one(t,r,g,k,d)
            assert m==z
            count += 1
            total += m
    print("One group, maps and total columns",count,total)
    for t,r,g,k,d in [(2,0,1,2,(0,0)), (3,0,1,3,(1,1,1)),
                      (2,1,1,3,(1,1)), (1,2,2,3,(1,))]:
        m,z = one(t,r,g,k,d)
        print("Outside",t,r,g,k,d,"columns, rank",m,z)
        assert z < m
    for groups,n in [([(1,1,0),(0,1,1)],(3,6,3)),
                     ([(1,2),(1,0)], (5,7))]:
        inputs,outputs = [(1,0),(0,1)],[(1,1),(2,1)]
        for s in (1,2):
            m,z = system(n,groups,inputs,outputs,[[1,1],[1,s]])
            print("Groups",groups,"determinant",s-1,"columns, rank",m,z)
            assert (m==z)==(s==2)


if __name__ == "__main__":
    test()
