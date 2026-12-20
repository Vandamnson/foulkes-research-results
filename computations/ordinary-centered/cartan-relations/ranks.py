"""Check the multiplier rank bounds by direct polynomial differentiation."""
from itertools import product
from collections import Counter
from koszul import add, eliminate, powers

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def reduce_power(v,j):
    assert v[j]
    return v[:j]+(v[j]-1,)+v[j+1:]


def binary(a,g,d):
    # The unknowns z_i have degree g in x,y. Equation i is
    # x^a z_i + x^(a-1) y z_{i+1} = 0.
    piv = {}
    for j in range(d+1):
        for n in range(g+1):
            v = {}
            if j<d:
                v[j,a+g-n,n] = 1
            if j:
                v[j-1,a-1+g-n,n+1] = 1
            eliminate(piv,v)
    return (d+1)*(g+1)-len(piv)


def monomial_system(mu,A,d):
    """Row raises and evaluation at row one. No Schur coefficients as input."""
    h = len(mu)
    assert len(set(A))==len(A) and len(set(map(sum,A)))==1
    assert all(len(m)==h for m in A)
    piv = {}
    dim = 0
    for rows in product(*(powers(t,h) for t in mu)):
        r = Counter()
        for i in range(1,h):
            for j,c in enumerate(rows[i]):
                if not c:
                    continue
                u = list(rows)
                u[i] = reduce_power(u[i],j)
                u[i-1] = add(u[i-1],tuple(int(k==j) for k in range(h)))
                r[i,tuple(u)] += c
        for z in powers(d,len(A)):
            col = {(i,u,z):c for (i,u),c in r.items()}
            for j,n in enumerate(z):
                if n:
                    u = (add(rows[0],A[j]),)+rows[1:]
                    col[0,u,reduce_power(z,j)] = n
            eliminate(piv,col)
            dim += 1
    return dim-len(piv)


def bound(mu,s):
    return sum(mu[0]-mu[min(i,len(mu)-1)] for i in range(1,s))


if __name__=='__main__':
    count = 0
    for a in range(2,6):
        for g in range(10):
            for d in range(1,12):
                assert binary(a,g,d)==max(0,g+1-d)
                count += 1
    print("binary chain systems",count)
    xs = [(2,0,0),(1,1,0),(1,0,1)]
    bin3 = [xs[0],xs[1],(0,2,0)]
    print("mu / multiplier space / bound / nullities from d=1")
    for mu in [(1,0,0),(1,1,0),(2,0,0),(2,1,0),(2,2,0),(2,1,1),(3,1,0)]:
        for name,A in [('xy',xs[:2]),('binary',bin3),('xyz',xs)]:
            j = 2 if name=='xyz' else 1
            b = mu[0]-mu[j]
            seq = [monomial_system(mu,A,d) for d in range(1,b+3)]
            assert all((n>0)==(d<=b) for d,n in enumerate(seq,1))
            print(mu,name,b,seq)
    print("mu / s / interpolation bound / nullities from d=1")
    for mu in [(1,0,0),(1,1,0),(2,0,0)]:
        for A in [xs+[(0,2,0)],xs+[(0,1,1)],list(powers(2,3))]:
            b = bound(mu,len(A))
            # Test the first degree beyond the bound and all degrees up to it.
            seq = [monomial_system(mu,A,d) for d in range(1,b+2)]
            assert seq[-1]==0
            print(mu,len(A),b,seq,flush=True)
