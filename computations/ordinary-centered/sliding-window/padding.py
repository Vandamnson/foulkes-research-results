"""Isometric padding with signed shifts, in factorial monomial norms."""
from collections import Counter
from itertools import combinations, product
from math import prod, factorial
from random import Random

rng = Random(2751)


def sample(t,l,k,parity):
    data = Counter()
    for i in range(l,k+1):
        if i%2!=parity:
            continue
        for rows in combinations(range(k),i):
            for _ in range(3):
                x = [0]*t
                for _ in range(i-l):
                    x[rng.randrange(t)] += 1
                data[tuple(x),rows] += rng.choice((-3,-2,1,2))
    return {key:c for key,c in data.items() if c}


def density(v,k):
    core,row,full = Counter(),Counter(),Counter()
    norm = 0
    for (alpha,S),c in v.items():
        fact = prod(factorial(x) for x in alpha)
        norm += c*c*fact
        for j,n in enumerate(alpha):
            if not n:
                continue
            for i in range(len(alpha)):
                beta = list(alpha)
                beta[j] -= 1
                beta[i] += 1
                d = v.get((tuple(beta),S),0)
                if d:
                    core[i,j] += n*c*d*prod(factorial(x) for x in beta)
        for j in S:
            for i in range(k):
                if i!=j and i in S:
                    continue
                T = tuple(sorted((set(S)-{j})|{i}))
                sign = (-1)**(S.index(j)+T.index(i))
                row[i,j] += sign*fact*c*v.get((alpha,T),0)
        for T in combinations(range(k),len(S)):
            full[S,T] += fact*c*v.get((alpha,T),0)
    return norm,core,row,full


if __name__ == "__main__":
    count = 0
    for t,l,k,parity in product((1,2,4),(1,2,3),(5,6),(0,1)):
        v = sample(t,l,k,parity)
        norm,core,row,full = density(v,k)
        assert norm>0
        for d in range(1,l+4):
            v = {(x+(1,),S):c for (x,S),c in v.items()}
            assert all(sum(x)==len(S)+d-l for x,S in v)
            core[t+d-1,t+d-1] = norm
            assert density(v,k)==(norm,core,row,full)
            count += 1
    print("padding steps",count,"including one old letter and degree zero")
    print("norm, core moment, row moment and full sector densities verified")
