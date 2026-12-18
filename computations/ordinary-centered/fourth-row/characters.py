"""Character tests via three independent constructions.

A skew LR candidate is checked by a tensor weight alternant. Rectangular
Schur functors of a monomial alphabet are expanded by interlacing chains.
The predicted highest weights are tested after full three-letter alternation.
"""
from examples import skew,centered
from budgets import frame
from coefficients import box,steps
from collections import Counter
from functools import cache
from itertools import product,combinations
from math import comb

@cache
def gtweight(shape,wt):
    r,s,t=shape+(0,)*(3-len(shape))
    i,j,k=wt
    if min(wt)<0 or r+s+t!=i+j+k:return 0
    return max(0,min(r,i+j-t)-max(i,j,s,i+j-s)+1)

def lr(beta,rho,tau):
    # [x^(beta+delta)] s_tau a_(rho+delta).
    ans=0
    for d,sign in steps(3):
        wt=tuple(beta[i]-rho[i+d[i]]+d[i] for i in range(3))
        ans+=sign*gtweight(tau,wt)
    return ans

def columns(st):
    for beta in box(3,12):
        for rho in box(3,beta[0]):
            if any(x>y for x,y in zip(rho,beta)):continue
            tau=skew(beta,rho)
            assert lr(beta,rho,tau)==1
            st['tensor alternants']+=1
            st['outside the complementary range']+=int(rho[0]>beta[2])
            p=tau+(0,)*(3-len(tau))
            if rho[0]<=beta[1]:assert p[0]-p[2]>=rho[0]-rho[1]
            st['nonzero distinguished shapes']+=int(centered(4,tau)>0)
    for b in (52,57,64):
        for v in range(2,b,4):
            for r in range(46,b+1,5):
                for s in range(0,r-45,4):
                    rho=(r,s,min(v,s)//2)
                    beta=(b+2,b,v)
                    tau=skew(beta,rho)
                    assert lr(beta,rho,tau)==1 and centered(4,tau)>0
                    st['positive spread certificates']+=1

alphabet=tuple((i,j,t-i-j) for t in range(4) for i in range(t+1) for j in range(t+1-i))
@cache
def schur(lam,n):
    if not lam:return {(0,0,0):1}
    if len(lam)>n:return {}
    z=alphabet[n-1]
    out=Counter()
    for child in product(*(range(y,x+1) for x,y in zip(lam,lam[1:]+(0,)))):
        m=sum(lam)-sum(child)
        u=tuple(m*i for i in z)
        for v,c in schur(tuple(i for i in child if i),n-1).items():
            out[(u[0]+v[0],u[1]+v[1],u[2]+v[2])]+=c
    return out

@cache
def constituents(lam,R):
    vals=schur(lam,comb(R+3,3))
    shapes=Counter()
    dim=0
    for w in vals:
        i,j,k=w
        if i<j or j<k:continue
        f=sum(sign*vals[tuple(a+b for a,b in zip(w,d))] for d,sign in steps(3))
        assert f>=0
        if f:
            shapes[w]=f
            dim+=f*(i-j+1)*(i-k+2)*(j-k+1)//2
    assert dim==sum(vals.values())
    return shapes

def rect(st):
    cases=set()
    for j in range(1,9):
        for sample in combinations(tuple(product(range(4),range(4))),j):
            case=frame(sample,Counter())
            if case[-1]<=3:cases.add(case)
    for j,P,Q,R in sorted(cases):
        for n in range(1,4 if j<=3 else 3):
            if R==0:continue
            v=constituents((n,)*j,R)
            expect=n*(2*P+Q)
            candidates=[s for s in v if sum(s)==expect and (P==Q or s[2]<=n*Q)]
            assert candidates,(j,n,P,Q,R)
            def casimir(s):return sum(x*(x+2-2*i) for i,x in enumerate(s))
            chosen=min(candidates,key=casimir)
            assert casimir(chosen)<=9*n*(j*R)**2+n*(n-1)*(2*P**2+Q**2)
            assert sum((x-n*y)**2 for x,y in zip(chosen,(P,P,Q)))<=9*n*(j*R)**2
            st['rectangular moment checks']+=1
            st['unequal expected exponents']+=int(P>Q)
            st['nonzero unequal last weight']+=int(P>Q>0)
    st['distinct rectangular characters']=constituents.cache_info().currsize

if __name__=='__main__':
    st=Counter()
    columns(st)
    rect(st)
    for x,y in sorted(st.items()):print(x,y)
