"""Two simultaneous degree tests on an exact local relation with two anchor sets."""
from math import prod
from random import Random
from sympy import Matrix
assert __debug__


def newton(v,pivot):
    # Newton recursion for e_{n+1} with p_1 set to zero, differentiated
    # at sum v_i = 0 in the single component pivot.
    assert sum(v)==0
    n=len(v)
    c=[(1,0)]
    for k in range(1,n+2):
        a=b=0
        for j in range(2,k+1):
            u,w=c[k-j]
            moment=sum(t**j for t in v)
            a+=(-1)**(j-1)*u*moment
            b+=(-1)**(j-1)*(w*moment+u*j*v[pivot]**(j-1))
        c.append((a/k,b/k))
    assert c[-1]==(0,-prod(v))
    return c[-1][1]


def test(d,l):
    p=d+l
    b=3*p
    J=list(range(l))
    old=list(range(p-1))
    P=list(range(p,2*p))
    new=list(range(2*p,3*p-1))
    change=P[:d]+J
    rng=Random(117*d+l)
    C=Matrix(p,b,lambda i,j:rng.randrange(1,19))
    # t=0 scaling on the top entries of J. y scales the bottom
    # entries of the eventual unused columns outside the new pivots.
    for i in range(d):
        for j in J: C[i,j]=0
    assert C[:,P].det() and C[:,change].det()
    n=b-p+1

    def derivative(piv,omit,scale):
        A=C.copy()
        for j in new:
            for i in range(d,p): A[i,j]*=scale
        X=Matrix([0 if i in omit+piv else i+1 for i in range(b)])
        vals=-A[:,piv].inv()*A*X
        for i,j in enumerate(piv): X[j]=vals[i]
        assert A*X==Matrix.zeros(p,1)
        result=0
        for anchors in (old,new):
            sites=[j for j in range(b) if j not in anchors]
            # Z_i = det(C_anchors,C_i) X_i, padded with n+1 copies of
            # a C entry on each active site. Identical total bottom
            # degree for the two summands. No X singleton is present.
            D=[A[:,anchors+[j]].det() for j in sites]
            v=[a*X[j] for a,j in zip(D,sites)]
            F=prod(A[d if j in (J if anchors==new else new[:l]) else 0,j]
                   for j in sites)**(n+1)
            k=sites.index(piv[0])
            z=newton(v,k)*D[k]*F
            if anchors!=omit: assert z==0
            result+=z
        return result

    assert derivative(P,old,1)
    # At the first nonzero t order (zero), each pivot inverse is
    # independent of y. All n+1 determinants in the surviving summand
    # have bottom degree at least l-1 and at most l in the new anchors.
    # Divide that predicted power off and check the remaining degree.
    lower=(n+1)*(l-1)
    values=[derivative(change,new,y)/y**lower for y in range(1,n+5)]
    assert values[0]
    for _ in range(n+2):
        values=[b-a for a,b in zip(values,values[1:])]
    assert not any(values)
    print("top bottom",d,l,"sites",b,"missing before and after",p-1,
          "t order 0","predicted y factor",lower,"finite differences zero")


if __name__=="__main__":
    for d,l in ((2,2),(2,3),(3,3),(3,4)): test(d,l)
