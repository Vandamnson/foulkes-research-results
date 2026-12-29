"""Coefficient checks for the determinant shuffle and the two auxiliary tests."""
from collections import Counter
from itertools import combinations, permutations


def det(rows, cols):
    for perm in permutations(range(len(rows))):
        inversions = sum(p > q for i,p in enumerate(perm) for q in perm[i+1:])
        yield (-1)**inversions, tuple((r,cols[p]) for r,p in zip(rows,perm))


def add(out, c, rows, cols, all_rows, big):
    for i,m in det(rows,cols):
        for j,t in det(all_rows,big):
            out[tuple(sorted(m+t))] += c*i*j


def shuffle(n):
    # Use generic Y with labels disjoint from A. Substitution allows overlap.
    a = tuple(range(n))
    count = 0
    for s in range(1,n+1):
        q = n-s+1
        y = tuple(range(n,n+q))
        for rows in combinations(a,q):
            out = Counter()
            add(out,1,rows,y,a,a)
            for L in combinations(a,q):
                z = list(a)
                for i,j in zip(L,y):
                    z[i] = j
                assert len(set(a) & set(z)) == s-1
                add(out,-1,rows,L,a,z)
            assert not any(out.values())
            count += 1
    print("size",n,"row sets",count,"all coefficient differences zero")


def marks(triples, receiver, occupied):
    options = Counter()

    def walk(i, used, graph, sign):
        if i == len(triples):
            options[tuple(sorted(used-occupied)),tuple(sorted(graph))] += sign
            return
        tri = triples[i]
        for j,x in enumerate(tri):
            if x in used or (receiver in tri and x != receiver):
                continue
            a,b = tri[:j]+tri[j+1:]
            edge = (min(a,b),max(a,b))
            new = used if x == receiver else used|{x}
            walk(i+1,new,graph+(edge,),sign*(-1)**j*(1 if a<b else -1))

    walk(0,occupied,(),1)
    return options


def tests():
    t,u = 0,1
    triples = []
    target = []
    for i in range(3):
        x,y,z = 2+3*i,3+3*i,4+3*i
        triples += [(t,x,y)]*2+[(t,x,u),(t,y,z)]
        target += [(t,x)]*2+[(t,y)]*2
    for r in range(-1,11):
        got = marks(triples,r,{t})
        if r == u:
            assert got == {((2,3,4,5,6,7,8,9,10),tuple(target)):-8}
        elif r != t:
            assert not got
    # r in the private block of t, with t free for marking
    assert not marks(triples,-1,set())
    for (_,graph),v in marks(triples,t,set()).items():
        assert v and sum(u in e for e in graph) == 3
    print("six doubled edges, desired coefficient -8, other receivers excluded")
    for h in range(6):
        for j in range(1,4):
            triples, target, used = [],[],[]
            for i in range(h):
                x,y,z = 2+3*i,3+3*i,4+3*i
                triples += [(t,x,y)]*2+[(t,x,z)]
                target += [(t,x)]*2+[(t,y)]
                used += [x,y,z]
            for i in range(j):
                x,y = 2+3*h+2*i,3+3*h+2*i
                triples += [(t,x,y)]*2
                target += [(t,x),(t,y)]
                used += [x,y]
            assert marks(triples,u,{t}) == {(tuple(used),tuple(target)):(-2)**(h+j)}
            leaves = h+2*j+3
            assert len(target)+7 == leaves+2*h+4
            assert h+leaves+4 == len(target)+7-h
    print("passive groups, 18 products, all coefficients and counts agree")


if __name__ == "__main__":
    tests()
    for n in range(1,6):
        shuffle(n)
