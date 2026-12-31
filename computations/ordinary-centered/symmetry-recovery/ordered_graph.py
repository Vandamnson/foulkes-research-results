"""Finite checks for the graph selector, using the standard library."""
from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction
from math import factorial, prod
from random import Random

M = 9
K = 31
prime = 1000003

def graph(n):
    edges = [(0,1,3),(0,2,1),(1,2,1),
             (n-2,n-1,3),(n-3,n-2,1),(n-3,n-1,1)]
    edges += [(i,i+1,2) for i in range(2,n-3)]
    assert all(sum(w for i,j,w in edges if a in (i,j)) == 4 for a in range(n))
    return edges

def orbit(n):
    def group():
        for l,r,flip in product((0,1),repeat=3):
            ids = list(range(n))
            if l: ids[0],ids[1] = ids[1],ids[0]
            if r: ids[-2],ids[-1] = ids[-1],ids[-2]
            if flip: ids.reverse()
            yield tuple(ids)
    return tuple(group())

def leading(n):
    e = graph(n)
    order = sum(i*w for i,j,w in e)
    allowed = set(orbit(n))
    c = [1,2]+[1]*(n-2)
    def angle(vals):
        a,b,f,d = vals
        def coord(i,j):
            return -c[i] if i<j else c[j]
        val = min(a,b)+min(f,d)-min(a,f)-min(b,d)
        unit = Fraction(coord(a,b)*coord(f,d),coord(a,f)*coord(b,d))
        return val,unit
    points = set()
    vmin = 10**8
    for tau in permutations(range(n)):
        graph_gap = order - sum(min(tau[i],tau[j])*w for i,j,w in e)
        bad = 0
        for k in range(2,n-1):
            if max(tau[:k])>=k and max(tau[-k:])>=k:
                bad += 1
        assert (bad==0)==(tau in allowed)
        assert graph_gap>=bad
        u,x = angle(tau[:4])
        v,y = angle(tau[::-1][:4])
        if not bad:
            assert u==v==1
            points.add((x,y))
        else:
            assert u>=-bad and v>=-bad
            worst = M*graph_gap+3*min(u-1,0)+min(v-1,0)
            assert worst>=1
            vmin = min(vmin,worst)
    signs = (Fraction(1,2),Fraction(-1,2))
    assert points == {(x,y) for x,y in product(signs,(1,-1))} | {
        (y,x) for x,y in product(signs,(1,-1))}
    print('valuation n',n,'permutations',factorial(n),'optimal',len(points),
          'least order off block',vmin)

def basis(n):
    H = orbit(n)
    for sigma in permutations(range(n)):
        if sigma != min(tuple(sigma[i] for i in g) for g in H):
            continue
        for a,b in product(range(4),range(2)):
            powers = Counter({(i,j):K for i,j in combinations(range(n),2)})
            def adjust(i,j,delta):
                x,y = sorted((sigma[i],sigma[j]))
                powers[x,y] += delta
            for i,j,w in graph(n):
                adjust(i,j,-M*w)
            for step,d in [(range(4),a),(range(n-1,n-5,-1),b)]:
                i,j,k,l = step
                adjust(i,j,d)
                adjust(k,l,d)
                adjust(i,k,-d)
                adjust(j,l,-d)
            assert min(powers.values())>=0
            q = K*(n-1)-4*M
            assert all(sum(w for pair,w in powers.items() if i in pair)==q for i in range(n))
            # Orienting all brackets in increasing order changes only column signs.
            yield tuple(powers.values())

def normalized(n,p,perm,z):
    def minor(indices):
        return prod(z[perm[j]]-z[perm[i]] for i,j in combinations(indices,2))%prime
    data = [(1,1),(0,1),(1,0)]
    gam = Counter()
    q = K*(n-1)-4*M
    D = 2*q*(n-3)
    for i in range(3,n):
        T = tuple(j for j in range(3,n) if j!=i)[:p-2]
        num = minor(T+(0,1))*minor(T+(2,i)) % prime
        den = minor(T+(0,2))*minor(T+(1,i)) % prime
        assert den and num
        data.append((den,num))
        for j in T+T+(0,1,2,i):
            gam[j] += q
    assert sum(gam.values()) == p*D and max(gam.values()) <= D
    ds = [(a*d-b*c)%prime for (a,b),(c,d) in combinations(data,2)]
    assert all(ds)
    return ds

def rank(rows):
    n = len(rows)
    assert all(len(row)==n for row in rows)
    for k in range(n):
        a = next(i for i in range(k,n) if rows[i][k])
        rows[k],rows[a] = rows[a],rows[k]
        factor = pow(rows[k][k],-1,prime)
        pivot = [x*factor%prime for x in rows[k][k:]]
        for i in range(k+1,n):
            row = rows[i][k:]
            q = row[0]
            if q:
                rows[i][k:] = [(x-q*y)%prime for x,y in zip(row,pivot)]
    return n

def full(n):
    rng = Random(77+n)
    z = rng.sample(range(1,prime),n)
    cols = list(basis(n))
    assert len(cols) == len(set(cols)) == factorial(n)
    for p in range(2,n-1):
        rows = []
        for perm in permutations(range(n)):
            values = normalized(n,p,perm,z)
            powers = [[pow(v,e,prime) for e in range(K+5)] for v in values]
            row = [prod(tab[e] for tab,e in zip(powers,col))%prime for col in cols]
            rows.append(row)
        print('full projection matrix n',n,'p',p,'rank',rank(rows),'mod',prime)

if __name__ == '__main__':
    for n in range(5,9):
        leading(n)
    full(5)
    full(6)
