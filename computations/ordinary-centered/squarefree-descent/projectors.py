"""Degree-by-degree recovery of a direction from the second derivatives.

Symmetric powers use ordinary monomials. A tensor is a dictionary indexed
by nondecreasing tuples. Coordinates on the dual space have the same format.
All arithmetic is exact.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement as tuples


def product(*letters):
    t = {():1}
    for v in letters:
        u = Counter()
        for i,c in t.items():
            for j,d in enumerate(v):
                u[tuple(sorted(i+(j,)))] += c*d
        t = {i:c for i,c in u.items() if c}
    return t


def contractions(t):
    # Every coordinate of partial_ell^2(t) is a quadric in ell.
    eq = {}
    for m,c in t.items():
        for a,i in enumerate(m):
            for b,j in enumerate(m):
                if a != b:
                    u = tuple(x for h,x in enumerate(m) if h not in (a,b))
                    eq.setdefault(u,Counter())[tuple(sorted((i,j)))] += c
    return list(eq.values())


def equations(n, inputs, q):
    p = list(tuples(range(n),q))
    rows = []
    for t in inputs:
        for g in contractions(t):
            for m in tuples(range(n),q-2):
                trow = {tuple(sorted(m+j)):v for j,v in g.items()}
                rows.append([trow.get(j,0) for j in p])
    return p, rows


def echelon(rows):
    basis = {}
    selected = []
    for row in rows:
        v = row[:]
        for j in range(len(row)):
            if not v[j]:
                continue
            if j not in basis:
                basis[j] = [Fraction(x,v[j]) for x in v]
                selected.append(row)
                break
            v = [x-v[j]*y for x,y in zip(v,basis[j])]
    return basis, selected


def det(matrix):
    a = [row[:] for row in matrix]
    v = 1
    prev = 1
    for j in range(len(a)):
        if not a[j][j]:
            p = next((i for i in range(j+1,len(a)) if a[i][j]),None)
            if p is None:
                return 0
            a[p],a[j] = a[j],a[p]
            v *= -1
        for i in range(j+1,len(a)):
            for k in range(j+1,len(a)):
                b = a[j][j]*a[i][k]-a[j][k]*a[i][j]
                assert b%prev == 0
                a[i][k] = b//prev
        prev = a[j][j]
    return v*prev


def orthogonal(rows):
    return [(-1)**i*det([r[:i]+r[i+1:] for r in rows])
            for i in range(len(rows)+1)]


def monomials(p,v):
    out = []
    for m in p:
        c = 1
        for i in m:
            c *= v[i]
        out.append(c)
    return out


def check(r):
    # z=(1,0,...), y_i=(-i,e_i). ell=(1,1,...,r) annihilates the y_i.
    n = r+1
    z = (1,)+(0,)*r
    ell = (1,)+tuple(range(1,n))
    y = [(-i,)+tuple(int(i==j) for j in range(1,n)) for i in range(1,n)]
    forms = [product(z,*([w]*r)) for w in y]
    coranks = []
    for q in range(2,r+2):
        p,rows = equations(n,forms,q)
        _,chosen = echelon(rows)
        coranks.append(len(p)-len(chosen))
    assert coranks[-1]==1 and not any(c==1 for c in coranks[:-1])
    norm = orthogonal(chosen)
    assert norm[0]
    assert norm==[norm[0]*a for a in monomials(p,ell)]
    recovered = [norm[p.index((0,)*(q-1)+(i,))] for i in range(n)]
    assert recovered == [norm[0]*x for x in ell]
    assert all(sum(x*t for x,t in zip(recovered,w))==0 for w in y)
    print("old rank",r,"coranks from q=2",coranks,"direction",ell)


if __name__ == "__main__":
    for r in (2,3,4):
        check(r)
    z,e,f = (1,0,0),(0,1,0),(0,0,1)
    for name,forms,expected in [
        ("three directions",[product(z,e,f)],3),
        ("one double point",[product(z,e,e)]*2+[product(z)]*2+
                            [product(f,f,f,f)],2),
        ("one simple point",[product(z,e,e),product(z,e,f),product(z,f,f)],1)]:
        coranks = []
        for q in range(2,8):
            p,rows = equations(3,forms,q)
            coranks.append(len(p)-len(echelon(rows)[0]))
        assert coranks[1:]==[expected]*5
        assert coranks[0]==expected+int(name=='one double point')
        print(name,"coranks from q=2",coranks)
