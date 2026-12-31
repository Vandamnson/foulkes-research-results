"""Exact operator checks in small ranks, independently of Schur extraction.

These compute ranks modulo a prime on permutation coinvariants, equivalent
to permutation invariants over C. An injective modular matrix is injective
over C. The modular kernel dimension is compared to the proposed singleton
formula. By itself a modular rank gives an upper bound on the complex
kernel dimension.
"""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product

prime = 1000003
assert all(prime % i for i in range(2,1001))


def rank(columns):
    rows = {}
    for v in columns:
        v = {key:n % prime for key,n in v.items() if n % prime}
        while v:
            pivot = min(v)
            if pivot not in rows:
                inv = pow(v[pivot], -1, prime)
                rows[pivot] = {k:(inv*n)%prime for k,n in v.items()}
                break
            t = v[pivot]
            for k,n in rows[pivot].items():
                z = (v.get(k,0)-t*n)%prime
                if z:
                    v[k] = z
                else:
                    v.pop(k,None)
    return len(rows)


def transfers(donors, receivers, c, reverse):
    """X and Y both binary. Receiver records its X1 and Y1 exponents."""
    states = {(tuple((x,c-x) for x in donors),receivers):1}
    order = list(product(range(len(donors)),range(len(receivers))))
    if reverse:
        order.reverse()
    for donor,receiver in order:
        new = Counter()
        for (D,R),value in states.items():
            for letter in (0,1):
                t = D[donor][letter]
                if t:
                    a,b = D[donor]
                    x,y = R[receiver]
                    D1 = D[:donor]+((a-int(letter==0),b-int(letter==1)),)+D[donor+1:]
                    R1 = R[:receiver]+((x+int(letter==0),y),)+R[receiver+1:]
                    new[D1,R1] += t*value
        states = new
    out = Counter()
    for (D,R),value in states.items():
        out[tuple(a for a,b in D),tuple(sorted(R))] += value
    return out


def check_transfer(g,i,r,c):
    j = i - (2-g)
    blocks = defaultdict(list)
    choices = list(product(range(i+1), range(j+1)))
    for D in product(range(c+1),repeat=g):
        for R in combinations_with_replacement(choices,r):
            v = transfers(D,R,c,False)
            assert v == transfers(D,R,c,True)
            assert v == transfers(D,R[::-1],c,False)
            weight = (sum(D)+sum(x for x,y in R),sum(y for x,y in R))
            blocks[weight].append(v)
    dimension = sum(map(len,blocks.values()))
    rk = sum(rank(v) for v in blocks.values())
    assert dimension == rk
    print("transfer g",g,"i",i,"r",r,"c",c,"dim",dimension,"rank",rk,
          "weight blocks",len(blocks))


def check_singletons(d,e,l):
    # Three X letters, two Y letters. The sites have Y degree 0 or 1.
    def xmon(i):
        return [(a,b,i-a-b) for a in range(i+1) for b in range(i+1-a)]
    def dec(x,j):
        return tuple(t-int(k==j) for k,t in enumerate(x))
    single = list(product(xmon(d+1),range(2)))
    blocks = defaultdict(list)
    for G in combinations_with_replacement(xmon(d), e):
        for S in combinations_with_replacement(single,l):
            weight=tuple(sum(t) for t in zip(*G,*(x for x,y in S)))+(sum(y for x,y in S),)
            v=Counter()
            for slot,(x,y) in enumerate(S):
                for j,n in enumerate(x):
                    if n:
                        G1=tuple(sorted(G+(dec(x,j),)))
                        v[(j,y),G1,S[:slot]+S[slot+1:]] += n
            blocks[weight].append(v)
    m = sum(map(len,blocks.values()))
    rk = sum(rank(v) for v in blocks.values())
    if d == 0:
        predicted = int(l==0)
    else:
        assert d == 1 and e>=2*l
        # Sym^l(Sym^2 Z times Y), Z and Y two-dimensional.
        weights = Counter(sum(z for z,y in word) for word in
                          combinations_with_replacement(list(product(range(3),range(2))),l))
        predicted = 0
        for a in range(l,2*l+1):
            b = 2*l-a
            dim = (e-a+1)*(e-b+2)*(a-b+1)//2
            predicted += dim * (weights[a]-weights[a+1])
    assert m-rk==predicted
    print("singleton d",d,"ground",e,"l",l,"dim",m,"rank",rk,"kernel",m-rk)


def main():
    for data in ((1,3,2,5),(1,3,3,6),(2,2,2,5),(2,2,3,6)):
        check_transfer(*data)
    for d,e,l in [(0,6,1),(0,6,2),(0,6,3),(1,5,1),(1,6,2),(1,7,3)]:
        check_singletons(d,e,l)


if __name__ == "__main__":
    main()
