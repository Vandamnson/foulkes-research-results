"""Pieri detection using integer incident frames with Ay=0."""
from itertools import combinations_with_replacement, permutations
from random import Random
from math import factorial, prod


def det_columns(columns):
    n = len(columns)
    assert all(len(c)==n for c in columns)
    return sum((-1)**sum(u>v for i,u in enumerate(p) for v in p[i+1:]) *
               prod(columns[i][p[i]] for i in range(n))
               for p in permutations(range(n)))


def mul(f,g):
    ans = [0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            ans[i+j] += x*y
    return ans


def veronese(r,A,y):
    # Evaluate Q with ∏(1+t/yi ∂_{1i}).  The same column
    # never gets differentiated twice. Terms in the determinant
    # expand with these column operators individually.
    pairs = list(combinations_with_replacement(range(r),2))
    m = len(pairs)
    out = [0]*(m+1)
    for p in permutations(range(m)):
        v = [(-1)**sum(u>w for i,u in enumerate(p) for w in p[i+1:])]
        for j,l in enumerate(p):
            a,b = pairs[l]
            col = A[j]
            v = mul(v,[col[a]*col[b],y[j]*((a==0)*col[b]+(b==0)*col[a])])
        for i,e in enumerate(v):
            out[i] += e
    return out


def delta(r,A,y):
    val = det_columns(A)
    ans = 0
    for j in range(r):
        ans += y[j]*det_columns(A[:j]+[[1]+[0]*(r-1)]+A[j+1:])
    return [val,ans]


def test(r,copies,more):
    rng = Random(12008+13*r+copies+177*more)
    N = copies*r*(r+1)//2+more*r
    order = (r+1)*copies+more
    # Each Veronese factor forces exactly one repeated occurrence
    # of coordinate 1. Disjoint ordinary determinants force none.
    ell = order-copies
    for attempt in range(1,25):
        A = [[rng.randint(-9,9) for _ in range(r)] for i in range(N)]
        y = [rng.choice([-1,1]) for i in range(N)]
        # Add an independent frame and one last column to impose Ay=0.
        A += [[int(i==j) for i in range(r)] for j in range(r)]
        y += [1]*r
        A += [[-sum(z*v[i] for z,v in zip(y,A)) for i in range(r)]]
        y += [1]
        assert all(not sum(z*v[i] for z,v in zip(y,A)) for i in range(r))
        v = [prod(y)]
        h = 0
        for _ in range(copies):
            u = h+r*(r+1)//2
            v = mul(v,veronese(r,A[h:u],y[h:u]))
            h = u
        for _ in range(more):
            u = h+r
            v = mul(v,delta(r,A[h:u],y[h:u]))
            h = u
        assert h==N
        actual = [i for i,value in enumerate(v) if factorial(i)*value]
        assert all(i<=ell for i in actual)
        if actual==list(range(ell+1)):
            print('rank',r,'Veronese copies',copies,'extra determinants',more,
                  'order',order,'detected 0 through',ell,'at sample',attempt)
            return
    raise AssertionError((r,copies,more))


for rank in (2,3):
    for extra in (0,2,4):
        for copies in (0,1,2,3):
            if extra+copies:
                test(rank,copies,extra)
