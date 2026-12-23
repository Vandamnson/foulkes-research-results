"""Construct normal monomials and evaluate both signed leading matrices."""
from collections import Counter
from itertools import combinations_with_replacement, permutations
from math import factorial, prod
from random import Random
from sympy import Matrix


def symbol(d,i,k):
    return tuple((d-k)*int(j==i)+k*int(j==(i+1)%d) for j in range(d))


def normal(eta,D):
    d = len(eta)
    assert d>=5 and min(eta)>=0 and max(eta)<=D and sum(eta)%d==0
    L = D+6*d
    terms = Counter()
    last = 0
    for i,a in enumerate(eta):
        last = (last+a-L)%d
        count = 1+int(i==0)
        terms[symbol(d,i,1)] = count
        rem = (last-count)%d
        ks = {0:(),1:(3,d-2),d-1:(2,d-3)}.get(rem,(rem,))
        assert all(2<=k<=d-2 for k in ks) and sum(ks)<=d+1
        for k in ks:
            terms[symbol(d,i,k)] += 1
    assert last==0
    for i,a in enumerate(eta):
        wt = sum(n*z[i] for z,n in terms.items())
        p,r = divmod(L-wt-a,d)
        assert r==0 and p>=0
        terms[symbol(d,i,0)] += p
    assert all(z.count(0)>=2 for z in terms)
    assert sum(terms.values())==L-sum(eta)//d
    assert all(a+sum(n*z[i] for z,n in terms.items())==L for i,a in enumerate(eta))
    return terms


def act(z,p):
    return tuple(z[i] for i in p)


def check(d):
    group = list(permutations(range(d)))
    rotations = [p for p in group if all((p[i]-i)%d==p[0] for i in range(d))]
    assert len(rotations)==d
    basis = [tuple(z.count(i) for i in range(d))
             for z in combinations_with_replacement(range(d),d)]
    tags = {symbol(d,i,1):(d if i==0 else 1) for i in range(d)}
    def value(z):
        return tags.get(z,0) if max(z)==d-1 else 1
    sample = normal(basis[0],d)
    values = {p:prod(value(act(z,p))**n for z,n in sample.items()) for p in group}
    assert {p for p in group if values[p]}==set(rotations)
    assert all(values[p]==(d*d if p[0]==0 else d) for p in rotations)
    for eta in basis:
        term = normal(eta,d)
        assert all(term[z]==sample[z] for z in tags)
        for p in rotations:
            assert prod(value(act(z,p))**n for z,n in term.items())==values[p]
    for parity in (0,1):
        sign = lambda p:(-1)**(parity*sum(i>j for k,i in enumerate(p) for j in p[k+1:]))
        ranks = [0,0]
        left = set(basis)
        while left:
            orbit = sorted({act(min(left),p) for p in rotations})
            left.difference_update(orbit)
            for case in range(2):
                m = Matrix.zeros(len(orbit))
                for j,eta in enumerate(orbit):
                    for p in rotations:
                        i = orbit.index(act(eta,p))
                        m[i,j] += sign(p)*(values[p] if case else 1)
                ranks[case] += m.rank()
        assert ranks[0]<ranks[1]==len(basis)
        print('d, parity, permutations, equal-edge rank, marked-edge rank:',
              d,parity,factorial(d),*ranks)


if __name__=='__main__':
    for d in (5,6,7):
        check(d)
    rand = Random(511)
    count = 0
    for d in (5,6,7,11,32,37,64):
        for rho in (0,1,2,17,10**6):
            for _ in range(8):
                # An arbitrary weak composition of d*rho.
                cut = sorted([0,d*rho]+[rand.randint(0,d*rho) for j in range(d-1)])
                normal(tuple(j-i for i,j in zip(cut,cut[1:])),d*rho)
                count += 1
    print('additional weight vectors:',count)
