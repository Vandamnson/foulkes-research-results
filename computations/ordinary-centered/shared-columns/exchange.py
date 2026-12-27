"""Compare direct slot exchange with the subset projections and invert."""
from collections import Counter
from fractions import Fraction as F
from itertools import product,combinations,permutations
from math import prod,comb,factorial
assert __debug__


def subsets(s):
    for a in range(s+1): yield from combinations(range(s),a)


def apply(v,A,perm):
    w=list(v)
    for i,j in zip(A,perm): w[i]=v[j]
    return tuple(w)


def projections(v,R):
    c=Counter()
    for A in subsets(len(v)):
        q=F(1,comb(R,len(A))*factorial(len(A)))
        for perm in permutations(A): c[apply(v,A,perm)]+=q
    return c


def direct(v,R):
    # Choose which pencil positions supply marked letters. The R ground
    # positions are shared, including the R-s extra factors.
    counts=Counter(v)
    c=Counter()
    for A in subsets(len(v)):
        feed=Counter(v[i] for i in A)
        # Product of coefficients from the individual two-by-two determinants.
        original=prod((-1)**k*comb(counts[i],k) for i,k in feed.items())
        typed=prod(comb(counts[i],k) for i,k in feed.items())
        polarization=factorial(R)//(factorial(R-len(A))*prod(factorial(k) for k in feed.values()))
        factor=F((-1)**len(A)*original,polarization*typed)
        for w in {apply(v,A,perm) for perm in permutations(A)}: c[w]+=factor
    return c


def test(v,R):
    words=sorted(set(permutations(v)))
    n=len(words)
    rows=[]
    for x in words:
        z=direct(x,R)
        assert projections(x,R)==z
        rows.append([z[y] for y in words])
    assert rows==[list(a) for a in zip(*rows)]
    # E-I/2 is strictly positive, and solving E*x=e0 recovers e0.
    A=[r[:] for r in rows]
    for i in range(n):
        A[i][i]-=F(1,2)
        assert A[i][i]>0
        for j in range(i+1,n):
            a=A[j][i]/A[i][i]
            for k in range(i+1,n): A[j][k]-=a*A[i][k]
    a=[row+[F(i==0)] for i,row in enumerate(rows)]
    for i in range(n):
        a[i]=[x/a[i][i] for x in a[i]]
        for j in range(n):
            if j!=i: a[j]=[x-a[j][i]*y for x,y in zip(a[j],a[i])]
    b=[r[-1] for r in a]
    assert all(sum(x*y for x,y in zip(row,b))==int(i==0) for i,row in enumerate(rows))
    # Inverse sends the repeated input to a vector with the same stabilizer.
    for i in range(len(v)-1):
        if v[i]==v[i+1]:
            assert all(b[words.index(apply(w,(i,i+1),(i+1,i)))]==x for w,x in zip(words,b))
    print("multiplicities",tuple(Counter(v).values()),"R",R,"rank",n,
          "constant eigenvalue",sum(rows[0]))


def real_sizes(groups,R):
    s=sum(groups)
    # At full sizes sum over possible counts k_i, checking a prescribed
    # assignment of letters to the exchanged slots and its orbit size.
    total=0
    for ns in product(*(range(x+1) for x in groups)):
        k=sum(ns)
        choices=prod(comb(x,y) for x,y in zip(groups,ns))
        assigns=factorial(k)//prod(factorial(z) for z in ns)
        coef=F((-1)**k*choices,choices)*(-1)**k
        coef*=F(factorial(R-k)*prod(factorial(z) for z in ns),factorial(R))
        assert coef*assigns==F(1,comb(R,k))
        total+=choices*assigns*coef
    assert total==F(R+1,R-s+1)
    print("full sizes",groups,"R",R,"constant eigenvalue",total)


if __name__=="__main__":
    for v in ((0,0,1),(0,0,1,1),(0,0,1,1,2),(0,0,0,1,1,1)):
        test(v,len(v)+2)
    real_sizes((8,8),18)
    real_sizes((12,24,12),52)
    real_sizes((16,16,32),86)
