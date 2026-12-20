"""Direct product ranks for (21) and an independent linear presentation test."""
from collections import defaultdict
from itertools import combinations_with_replacement, product
from math import comb

from tableaux import monomials, reduce_column
from flags import multiply


def hyperplane(a,n,h):
    # Keep every monomial in W except x_1^a. Work in the full X space.
    # Split by weight to reduce memory. This calls no highest-weight code.
    raw = monomials(a,h)
    assert raw[0] == (a,)+(0,)*(h-1)
    basis = monomials(n-1,h)
    rank = defaultdict(dict)
    count = 0
    for indices in combinations_with_replacement(range(len(basis)),a):
        tail = tuple(basis[i] for i in indices)
        wt = tuple(map(sum,zip(*tail)))
        for t in raw[1:]:
            weight = tuple(x+y for x,y in zip(wt,t))
            col = multiply((t,)+tail,'X')
            reduce_column(rank[weight],col)
            count += 1
    dim = comb(comb(n+h-1,h-1)+a-1,a)
    missing = dim-sum(len(p) for p in rank.values())
    assert (a*n,)+(0,)*(h-1) not in rank
    if n>=a+1:
        assert missing == 1
    return count,dim,missing


def envelope(q,m,d):
    # Use all coefficients of (u_0+...+u_{q-1}t^{q-1})(v_0+...+v_{m-1}t^{m-1}).
    # No two nonzero polynomials have zero product. This is a test of
    # the last Koszul step only, independent of the Foulkes modules.
    ker = {}
    if d:
        for z in monomials(d-1,q):
            for k in range(q+m-1):
                col = {}
                for i,j in product(range(q),range(m)):
                    if i+j == k:
                        w = list(z)
                        w[i] += 1
                        col[tuple(w),j] = 1
                reduce_column(ker,col)
    return m*comb(q+d-1,d)-len(ker)


if __name__ == '__main__':
    print("a n h columns dimension codimension of restricted product")
    for a,n,h in [(2,3,2),(2,3,4),(3,4,2),(3,4,3),(3,5,3),(4,5,2),
                   (4,5,3),(5,6,2),(6,7,2)]:
        print(a,n,h,*hyperplane(a,n,h),flush=True)
    print("q m dimensions for relative degrees zero through m (auxiliary systems)")
    for q,m in [(1,4),(3,1),(2,4),(3,4),(4,3),(5,5)]:
        dims = [envelope(q,m,d) for d in range(m+1)]
        assert dims[-1] == 0
        if q>=2:
            assert dims[-2] > 0
        print(q,m,*dims)
