"""A labelled collision resolved by an explicit SU(2) average."""
from itertools import combinations_with_replacement,permutations,product
from functools import cache
from math import comb, factorial
from collections import Counter
from sympy import Matrix, Rational as Q


@cache
def entry(i,j):
    # Coefficient x^(2-i)y^i in (a*x+c*y)^(2-j)(b*x+d*y)^j.
    return {(2-j-u,j-i+u,u,i-u):comb(2-j,u)*comb(j,i-u)
            for u in range(3-j) if 0<=i-u<=j}


def times(f,g):
    res = Counter()
    for e,c in f.items():
        for h,d in g.items():
            res[tuple(x+y for x,y in zip(e,h))] += c*d
    return res


def haar(f):
    # g=(x,y,-conj(y),conj(x)) with (x,y) uniform on the unit sphere.
    return sum(val*Q((-1)**k*factorial(i)*factorial(k),factorial(i+k+1))
               for (i,j,k,h),val in f.items() if i==h and j==k)


@cache
def matrix_entry(top, bottom, padding):
    poly = {(0,0,0,0):1}
    for i,j in zip(top,bottom):
        poly = times(poly,entry(i,j))
    for j in padding:
        poly = times(poly,entry(1,j))
    return haar(poly)


def test(dim):
    # Ordinary copy Sym^3 V, plus V(old) tensor Sym^2 V(new).
    # Values 1,0,2 stand for xy,x^2,y^2.
    N = 3
    inputs = [((1,1,1),v) for v in combinations_with_replacement(range(dim),3)]
    inputs += [((1,0,2),(a,b,c)) for a in range(dim)
               for b,c in combinations_with_replacement(range(dim),2)]
    positions = list(permutations(range(N)))
    labelwords = sorted({tuple(tag[i] for i in p) for tag,v in inputs for p in positions})
    data = list(product(range(dim),repeat=N))
    def sym(tag,v):
        # Symmetrize the two new pieces of the donor first, then sites
        # and the two possible orders of the alphabet.
        variants = [v] if tag==(1,1,1) else [v,(v[0],v[2],v[1])]
        return Counter((tuple(word[i] for i in p), tuple(state[i] for i in p))
                       for word in (tag,tuple(2-t for t in tag))
                       for state in variants for p in positions)
    cols = [sym(tag,v) for tag,v in inputs]
    plain = Matrix([[sum(x.get((l,u),0) for l in labelwords) for x in cols] for u in data])
    labelled = [Matrix([[x.get((l,u),0) for x in cols] for l in labelwords]) for u in data]
    assert all(all(row==block.row(labelwords.index(tuple(2-i for i in l)))
                   for row,l in zip([block.row(i) for i in range(block.rows)],labelwords))
               for block in labelled)
    assert plain.rank()==comb(dim+2,3)
    assert Matrix.vstack(*labelled).rank()==len(inputs)
    # Find the common multiplier Q with n=3 by evaluating at ground xy.
    # Matrix coefficients of Q only require weight (3,3).
    padding = [(1,1,1),(0,1,2)]
    high = list(product(range(3),repeat=N))
    tests = [Matrix([[matrix_entry(top,l,h) for l in labelwords] for top in high])
             for h in padding]
    projection = Matrix([[Q(int(t==l)+int(t==tuple(2-i for i in l)),2)
                          for l in labelwords] for t in high])
    R = Matrix.hstack(*(v.reshape(v.rows*v.cols,1) for v in tests))
    sol,params = R.gauss_jordan_solve(projection.reshape(projection.rows*projection.cols,1))
    assert not params.rows
    P = sol[0]*tests[0]+sol[1]*tests[1]
    assert P==projection
    outcome = Matrix.vstack(*(P*block for block in labelled))
    assert outcome.rank()==len(inputs)
    print('dim, inputs, rank without labels, rank with averaged labels:',
          dim,len(inputs),plain.rank(),outcome.rank())
    print('multiplier coefficients at (1,1,1), (0,1,2):', tuple(sol))


if __name__=='__main__':
    for dim in (2,3):
        test(dim)
