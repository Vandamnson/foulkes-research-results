"""Check the signed determinant expansion, symmetries and evaluation at a collision."""
from math import prod, isqrt
from random import Random

P=10009
assert __debug__ and all(P%i for i in range(2,isqrt(P)+1))
gen=Random(371)


def det(rows):
    M=[list(row) for row in rows]
    v=1
    for i,row in enumerate(M):
        j=next((j for j in range(i,len(M)) if M[j][i]%P),None)
        if j is None:
            return 0
        if i!=j:
            M[i],M[j]=M[j],M[i]
            v=-v
        v=v*M[i][i]%P
        g=pow(M[i][i],-1,P)
        for j in range(i+1,len(M)):
            t=g*M[j][i]%P
            M[j]=[(x-t*y)%P for x,y in zip(M[j],M[i])]
    return v


def mono(f,v):
    return prod(pow(x,c,P) for x,c in zip(v,f))%P


def derivative(f,v,u):
    ans=0
    for i,c in enumerate(f):
        if c:
            ans+=u[i]*c*mono(f[:i]+(c-1,)+f[i+1:],v)
    return ans%P


def lift(F,points):
    ans=0
    for j,u in enumerate(points):
        Q=points[:j]+points[j+1:]
        ans+=det(Q)*det([[derivative(f,v,u) for v in Q] for f in F])
    return ans%P


def collision(F,u,Q):
    # Expand along the omitted exterior argument, using Euler at u.
    a=len(F)
    ans=0
    for i,f in enumerate(F):
        rest=F[:i]+F[i+1:]
        ans+=(-1)**i*a*mono(f,u)*det([[derivative(g,v,u) for v in Q] for g in rest])
    return ans%P


def checks(a):
    p=3*a//2-5
    # Distinct ternary monomials with the maximal allowed total z-degree.
    heights=[p//a+(i<p%a) for i in range(a)]
    F=tuple((a-z-i,i,z)for i,z in enumerate(heights))
    assert all(min(f)>=0 for f in F)
    count=0
    for t in range(12):
        pts=[tuple(gen.randrange(1,P)for i in range(a))for j in range(a+1)]
        G=lift(F,pts)
        swap=pts[:]
        gen.shuffle(swap)
        assert G==lift(F,swap)
        u,Q=pts[0],pts[2:]
        G=lift(F,[u,u]+Q)
        assert G==2*det([u]+Q)*collision(F,u,Q)%P
        if G:
            count+=1
        assert not lift(F,[u,u,u]+Q[1:])
    assert count>0
    print('degree',a,'outside',p,'nonzero two equal',count,'of 12')


if __name__=='__main__':
    for a in range(6,15,2):
        checks(a)
