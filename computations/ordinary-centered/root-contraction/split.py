"""Coefficient, character and degree checks for Split-row.md, stdlib only."""
from itertools import permutations, product
from math import prod, factorial
from cluster import G, hw
from width_four import obstruction


def coeff(s,t,r):
    # Four-slot split. All binary sites are (1,u), L=(1,0).
    # Check the actual coefficient expanded over placements of all sites
    # except the fourth powers, whose assignment is forced. Normalize away
    # their internal permutations and the C4 binary factor.
    w=4+r
    roots=[0,0,1,1]+list(range(2,2+r))
    A=list(range(10,10+s))
    B=list(range(20,20+t))
    C=roots[4:]
    U=A+B+C+[0,0,1,1]
    powers=[3]*s+[2]*t+[1]*r+[1]*4
    def F(x):return prod(x-y for y in roots)
    # d/dz in direction (0,1)
    def DF(x):return sum(prod(x-y for i,y in enumerate(roots) if i!=k) for k in range(w))
    def delta(v):return prod(y-x for j,y in enumerate(v) for x in v[:j])
    def sign(seq):return (-1)**sum(y<x for j,y in enumerate(seq) for x in seq[:j])
    def phi(v):
        n=len(v)
        e=w+t+r
        if n==1: return 1
        cycle=sum(prod((p[i]-p[i-1])**2 for i in range(n)) for p in permutations(v))
        return delta(v)*cycle**(e//4)
    # Columns are labelled by positions in the inputs. Permutation sends
    # positions to output indices. Shift of the common w columns omitted.
    R=s+t+r
    cols=[list(range((s if k<=3 else 0)+(t if k<=2 else 0)+(r if k==1 else 0)))+
          [R+j for j in range(4) if j!=k-1] for k in range(1,5)]
    val=0
    for perm in permutations(range(len(U))):
        # Fill the slot polynomials exactly before evaluating any minors.
        V=[U[i] for i in perm]
        factor=(prod(F(x) for x in V[s:s+t])*
                prod(DF(x) for x in V[s+t:R])*delta(V[s+t:R])*
                phi(V[:s]+[V[-1]]))
        if not factor:continue
        # Every unsplit letter must be selected in all the minors
        # containing its row. Removing the first w common columns leaves
        # the same cofactor sign up to a fixed common sign.
        minors=[]
        for k,col in enumerate(cols,1):
            sites=[perm[i] for i in col]
            fixed=[i for i in range(R) if powers[i]>=k]
            if not set(fixed)<=set(sites):break
            leftover=[i for i in sites if i not in fixed]
            terms={}
            for i in leftover:
                if i<R:continue
                a,b=[z for z in leftover if z!=i]
                terms[i]=sign([sites.index(j) for j in [a,b,i]+fixed])*(U[b]-U[a])
            minors.append(terms)
        if len(minors)!=4:continue
        val+=factor*sum(prod(d.get(i,0) for i,d in zip(P,minors))
                        for P in permutations(range(R,R+4)))
    expected=4*prod(F(x) for x in B)*prod(DF(x) for x in C)*delta(C)
    expected*=(phi(A+[0])+phi(A+[1]))*12*factorial(s+1)*factorial(t)*factorial(r)
    assert abs(val)==abs(expected)>0,(s,t,r,val,expected)
    return val


def string_bound(p,s,t,r):
    a=p+s+t+r+2
    w=p-1
    M=a-2-w
    J=(3*(a-3)+w*((a-4-t-r)%4)+r*(a-w-r+2)+
        ((s+1)*((a-3-s)%4) if s else a-3))
    assert a==M+p+1 and p<=M and 2*M+t<=J-(a+3)<=J<=13*M
    c=3 if t%2 else 4
    n=(t-20-c)//2
    assert n>=8
    for omega in range((4*p+3*s+2*t+r)%2,a+4,2):
        v=J-omega
        assert any(0<=2*n*M-v+c*M-2*D<=4*n*(M//2)
                   and (2*n*M-v+c*M-2*D)%4==0 for D in (M,M-1))
    return J,M


def main():
    for s,t,r in [(0,1,0),(1,1,0),(1,1,1),(1,1,2),(2,1,0),(0,2,2)]:
        print("normalized coefficient",s,t,r,coeff(s,t,r))
    cases=0
    for t,r,s,b in product(range(40,121),range(3),(0,1,2,5,18,40,97),range(-3,2)):
        p=t+r+b
        J,M=string_bound(p,s,t,r)
        cases+=1
    print("degree and seed bounds",cases)
    for p,s,t,r in [(37,0,40,0),(40,1,40,2),(42,7,41,0),(45,15,42,2)]:
        J,M=string_bound(p,s,t,r)
        obs=hw(obstruction(p+s+t+r+2,(3,)*r+(2,)*t+(1,)*s))
        gaussian=hw(G(M,t))
        assert obs and max(obs.values())<=24
        assert all(gaussian.get(J-o,0)>=26 for o in obs)
        print("direct Gaussian check",p,s,t,r,"J",J,"types",len(obs))


if __name__=='__main__':
    main()
