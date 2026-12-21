"""Binary evaluations of the polynomial identities in the change of outside group.
Each coordinate is a truncated series over Q. No numerical evaluation of a pole is used.
"""
from fractions import Fraction as Q
from math import comb
from itertools import permutations,combinations
from random import Random
assert __debug__
T=3
Z=(Q(0),)*(T+1)


def scalar(n):
    return (Q(n),)+Z[1:]


def add(*args):
    return tuple(map(sum,zip(*args))) if args else Z


def mul(*args):
    z=scalar(1)
    for a in args:
        z=tuple(sum(z[i-h]*a[h] for h in range(i+1)) for i in range(T+1))
    return z


def power(a,n):
    if n<0:
        assert a[0]
        b=[Q(1)/a[0]]
        for i in range(1,T+1):
            b.append(-sum(b[i-j]*a[j] for j in range(1,i+1))/a[0])
        return power(tuple(b),-n)
    z=scalar(1)
    while n:
        if n%2:
            z=mul(z,a)
        n//=2
        a=mul(a,a)
    return z


def symmetric(points,cap):
    # Dehomogenize with respect to y, keeping a transverse indeterminate.
    a=[scalar(1)]+[Z]*cap
    for u,v in points:
        for k in range(cap,-1,-1):
            a[k]=add(mul(a[k],u),mul(a[k-1],v) if k else Z)
    return a


def ev(P,B):
    return add(*(mul(p,b) for p,b in zip(P,B)))


def lift(R,U):
    # Solve the upper triangular linear equations for a lift in the y basis.
    ans=[Z]*len(R)
    for i in reversed(range(len(R))):
        rest=ev(ans[i+1:],U[1:])
        ans[i]=mul(power(U[0],-1),add(R[i],mul(scalar(-1),rest)))
    assert restrict(ans,U,len(R)-1)==R
    return ans


def restrict(P,U,p):
    return [ev(P[i:],U) for i in range(p+1)]


def projection(P,U,p):
    L=lift(restrict(P,U,p),U)
    ans=[add(v,mul(scalar(-1),w)) for v,w in zip(P,L+[Z]*(len(P)-len(L)))]
    assert restrict(ans,U,p)==[Z]*(p+1)
    return ans


def raw(a,s,r,L,k):
    # x^(s+r) y^(L-r) times y^(a-s-L-k) z_1^k, in y,z_1 coordinates.
    assert s>=T and 0<=k<=a-s-L
    P=[Z]*(a+1)
    for i in range(min(s+r,T)+1):
        P[k+i]=tuple(Q((-1)**i*comb(s+r,i),comb(a,k+i)) if m==i else Q(0) for m in range(T+1))
    return P


def average(tests,powers,allpoints):
    rows=[[ev(P,Q0) for Q0 in powers]+[ev(P,allpoints)] for P in tests]
    terms=[]
    for roles in permutations(range(len(tests)),len(powers)):
        chosen=[rows[k][i] for i,k in enumerate(roles)]
        terms.append(mul(*chosen,*(v[-1] for i,v in enumerate(rows) if i not in roles)))
    return add(*terms)


def run(L,p,j,q,r,seed):
    rng=Random(seed)
    a=14+L
    s=T+1
    high=s+2
    def pt():
        u,v=rng.randrange(1,5),rng.randrange(1,5)
        return ((Q(u),Q(v))+Z[2:],scalar(v))
    def form(k):
        return [scalar(rng.randrange(-4,6)) for _ in range(k+1)]
    pts=[pt() for _ in range(a)]
    inside=pts[:j]
    returned=pts[j:p]
    outside=pts[p:]
    W=symmetric(outside,a)
    V=symmetric(returned,a)
    B=symmetric(pts[j:],a)
    allpts=symmetric(pts,a)
    C=L*(L+1)+L
    powers=[symmetric([z]*a,a) for z in inside]
    def av(P):
        return average(P,powers,allpts)
    fixes=lift([scalar(1)]+[Z]*p,W)
    new=lift([scalar(1)]+[Z]*j,B)
    assert B[0]==mul(W[0],V[0])
    for _ in range(3):
        R=form(j)
        assert lift(lift(R,V)+[Z]*(p-j),W)==lift(R,B)+[Z]*(p-j)
    prefix=power(W[0],C)
    newprefix=power(B[0],C)
    nonconstant=terms=0
    for z in returned:
        u,v=z
        old=ev(raw(a,s,r,L,2),symmetric([z]*a,a))
        assert old==mul(power(scalar(u[0]),s+r),power(u,a-s-r-2),power(v,2))
        prefix=mul(prefix,old,power(u,C-L))
        newprefix=mul(newprefix,power(scalar(u[0]),s+r),power(u,a-s-L-2),power(v,2))
    for h in range(j+1):
        tests=[raw(a,high,r,L,i) for i in range(h)]
        free=[form(p) for _ in range(j+q-h)]
        lifts=[lift(G,W) for G in free]
        left=mul(prefix,av(tests+lifts+[fixes]*r))
        right=mul(newprefix,av(tests+lifts+[new]*r))
        assert left==right
        nonconstant+=bool(any(left[1:]))
        # Expand all remaining free tests into projection plus restriction.
        projected=[projection(D,B,j) for D in tests]
        P=[projection(G,B,j) for G in lifts]
        H=[lift(restrict(G,V,j),B) for G in free]
        for i in range(len(free)):
            assert P[i]==lift(projection(free[i],V,j),W)
        total=Z
        for size in range(j-h+1):
            for ids in combinations(range(len(free)),size):
                expanded=[P[i] if i in ids else H[i] for i in range(len(free))]
                total=add(total,av(projected+expanded+[new]*r))
                terms+=1
        assert total==av(projected+lifts+[new]*r)
    return terms,nonconstant


if __name__=="__main__":
    values=[]
    for i,args in enumerate([(2,2,1,1,0),(2,2,1,2,4),(3,3,1,1,5),(3,3,2,1,1),
                              (3,3,2,1,4),(4,4,2,1,6),(4,4,3,1,1),(4,4,3,1,5)]):
        value=run(*args,i+100)
        print("L p j free fixed",*args,"terms varying",*value,flush=True)
        values.append(value)
    print("totals",*map(sum,zip(*values)))
