"""A coupled site exponential exp(p1+q1+t*p1*q1) with both root lists.
Compare direct alternants with independent one-box branching.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import permutations
from math import factorial, prod
assert __debug__


def fall(x,k):
    return prod(range(x-k+1,x+1))


@cache
def poly(lam,C):
    # Coefficients of [s_lam] exp(x p1) R_C, indexed by degree lost from |lam|.
    root=[Q(1)]
    for c in C:
        root.append(Q())
        for j in range(len(root)-1,0,-1):
            root[j]-=root[j-1]/c
    m=len(lam)
    out=Counter()
    for pi in permutations(range(m)):
        sign=(-1)**sum(i>j for k,i in enumerate(pi) for j in pi[k+1:])
        z=Counter({0:Q(sign)})
        for i,v in enumerate(lam):
            b=v+pi[i]-i
            new=Counter()
            for j in range(min(b+1,len(root))):
                for k,u in z.items():
                    new[j+k]+=u*root[j]/factorial(b-j)
            z=new
        out.update(z)
    assert out[0]>0
    return dict(out)


def by_derivative(lam,C,k):
    return sum(w*fall(sum(lam)-j,k) for j,w in poly(lam,C).items())


@cache
def by_corners(lam,C,k):
    if k==0:
        return sum(poly(lam,C).values())
    return sum(by_corners(tuple(v-(j==i) for j,v in enumerate(lam)),C,k-1)
               for i,r in enumerate(lam) if r and (i+1==len(lam) or r>lam[i+1]))


def values(lam,C,limit,verify):
    den=poly(lam,C)[0]
    out=[]
    for k in range(limit+1):
        c=by_derivative(lam,C,k)
        if verify:
            assert c==by_corners(lam,C,k)
        out.append(c/den)
    return out


def ratio(n,sign):
    a=n**4
    t=Q(sign,a)
    nu=(n,n//2)
    mu=(n-1,n//2,n//3)
    C=(2*n,2*n,3*n)
    D=(2*n,3*n,4*n,5*n)
    assert sum(nu)+sum(mu)>min(C+D)>max(nu+mu)
    limit=min(sum(nu),sum(mu))
    row=values(nu,C,limit,n<=12)
    col=values(mu,D,limit,n<=12)
    scalar=joint=Q()
    for k,(x,y) in enumerate(zip(row,col)):
        weight=t**k/factorial(k)
        scalar+=weight*fall(sum(nu),k)*fall(sum(mu),k)
        joint+=weight*x*y
    main=prod(1-Q(v,c) for lam,centers in ((nu,C),(mu,D))
              for v in lam for c in centers)
    assert scalar>0 and joint>0 and joint!=scalar*row[0]*col[0]
    return abs(joint/(main*scalar)-1),abs(joint/(row[0]*col[0]*scalar)-1)


if __name__=="__main__":
    for sign in (-1,1):
        prev=None
        for n in (6,12,24,48,96,192):
            u,v=ratio(n,sign)
            if prev:
                assert u<prev[0] and v<prev[1]
            prev=u,v
            print("sign",sign,"scale",n,"relative discrepancies (root product, exact roots)",
                  format(float(u),".6g"),format(float(v),".6g"))
