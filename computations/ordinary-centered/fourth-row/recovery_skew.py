"""Non-complementary rank-three couplings and recovery in two radial variables."""
from collections import Counter
from functools import cache
from itertools import combinations,permutations
from math import factorial
from random import Random
from examples import skew,centered
from recovery_block import determinant,rec,poly,Poly


def recover(r,j,extra,F,rng,st):
    k=3
    tau=skew((r+extra,r,j),(r,0,0))
    assert tau==tuple(x for x in (r+extra,j) if x) and j<r and centered(4,tau)>0
    rec.H=r
    E=next(e for e in (2,4,6) if k*e+min(F-2,0)>r)
    mat=[tuple(rng.randrange(-5,6) for _ in range(k)) for i in range(k)]
    while not determinant(mat):mat=[tuple(rng.randrange(-5,6) for _ in range(k)) for i in range(k)]
    basis=determinant(mat)
    zero=tuple(-sum(z) for z in zip(*mat))
    b=[v+(0,0) for v in mat]
    free=[]
    for i in range(2):
        z=Poly({(i,1-i):1})
        free.append(tuple(z*rng.randrange(1,5) for _ in range(k))+((2,1) if i else (3,-2)))
    b.append(tuple(a-y-w for a,y,w in zip(zero+(0,0),*free)))
    b.extend(free)
    sites=tuple(range(k+3))

    @cache
    def scalar(I):
        return determinant([b[i][:k] for i in I])

    @cache
    def mixed(I):
        return determinant([b[i] for i in I])

    def coupling(rows,other):
        ans=0
        for i,h,l in permutations(range(4),3):
            u=tuple(a-b for a,b in zip(rows[h],rows[i]))
            v=tuple(a-b for a,b in zip(rows[l],rows[i]))
            for w in other:
                z=determinant([u,v,w[:3]])**j
                s=determinant([u[:2],w[:2]])**(r-j)
                ans+=u[0]**extra*s*z
        return ans

    result=poly(0)
    # The k! orders within the pivot rows agree since E and u are even.
    for block in combinations(sites,k+1):
        rest=tuple(j for j in sites if j not in block)
        fac=poly(0)
        for omit in block:
            I=tuple(j for j in block if j!=omit)
            value=mixed(tuple(sorted(I+rest)))**2
            for h in block:
                A=tuple(j for j in block if j!=h)
                value*=scalar(A)**(E+(F-2)*int(h==omit))
            if block[-1]>k:
                assert value==0
                st['incorrect block orders killed']+=factorial(k)
            fac+=value
        if fac!=0:
            result+=factorial(k)*fac*coupling([b[i][:k] for i in block],[b[i] for i in rest])
    expected=factorial(k+1)*basis**((k+1)*E+F)*coupling(mat+[zero],free)
    expected*=determinant([w[-2:] for w in free])**2
    assert all(sum(m)>=r for m in result.d)
    top=Poly({m:x for m,x in result.d.items() if sum(m)==r})
    assert top==expected and top!=0
    st['nonzero skew recoveries']+=1
    st['strictly positive last scalar part']+=int(j>0)
    st['unequal top two scalar parts']+=int(extra>0)
    st['additional pivot power']+=int(F>0)
    st['higher free-degree terms']+=sum(sum(m)>r for m in result.d)

if __name__=='__main__':
    st=Counter()
    rng=Random(15601)
    for r in (2,4,6):
        for j in range(0,r,2):
            for extra in (0,2):
                for F in (0,2):
                    for _ in range(4):recover(r,j,extra,F,rng,st)
    for key,v in sorted(st.items()):print(key,v)
