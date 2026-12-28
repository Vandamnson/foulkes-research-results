"""Full negative-twist Weyl extraction and the proposed two-variable elimination."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations

@cache
def terms(mu):
    out=Counter()
    for r in range(1,len(mu)+1):
        for group in combinations(range(len(mu)),r):
            for k in range(1,mu[group[-1]]+1):
                alpha=list(mu)
                for i in group: alpha[i]-=k
                out[r,k,tuple(sorted(filter(None,alpha),reverse=True))]+=r
    return out

def factors(t,r,k):
    # (signed logarithmic coefficient, u-degree, binary highest weight
    # before applying the kth Adams operation)
    if t in (0,1):
        if r==1: yield (-1)**k,0,1
        yield (-1)**((r+1)*(k-1)),k,t+r-1
    else:
        assert t==2
        for d,sign in [(r+2,-1)]+([(r,1)] if r>1 else []):
            yield (-1)**(r*(k-1)),0,d
            yield (-1)**((r+1)*(k-1)),k*sign,d

@cache
def mono(t,mu):
    if not mu: return {(0,0):1}
    n=sum(mu)
    out=Counter()
    for (r,k,alpha),mult in terms(mu).items():
        sub=mono(t,alpha)
        for h,j,d in factors(t,r,k):
            scalar=h*mult
            for (u,z),coeff in sub.items():
                for e in range(-d*k,d*k+1,2*k):
                    out[u+j,z+e]+=scalar*coeff
    assert all(v%n==0 for v in out.values())
    return {x:v//n for x,v in out.items() if v}

@cache
def schur(t,mu):
    out=Counter()
    for seq in permutations(range(len(mu))):
        alpha=[a-i+j for i,(a,j) in enumerate(zip(mu,seq))]
        if min(alpha,default=0)<0: continue
        sign=(-1)**sum(i>j for i,j in combinations(seq,2))
        for x,v in mono(t,tuple(sorted(filter(None,alpha),reverse=True))).items():
            out[x]+=sign*v
    return {x:v for x,v in out.items() if v}

def quotient(theta):
    num=schur(2,theta)
    n=sum(theta)
    out=Counter()
    for z in {z for j,z in num}:
        for j in range(n,-n-1,-1):
            out[j,z]=num.get((j,z),0)-out[j+1,z]
        assert out[-n,z]==0
    for (j,z),val in out.items():
        assert val==out[j,-z]
        if z>=0: assert val>=out[j,z+2]
    return {x:v for x,v in out.items() if v}

def predict(mu):
    m,l,*theta=mu
    out=Counter()
    for (j,z),v in quotient(tuple(theta)).items():
        for k in range(l-m,m-l+1,2): out[m+l+j,z+k]+=v
    return dict(out)

def examples():
    for v in range(1,6):
        for w in range(1,4):
            for f in range(3):
                yield (v+w+f,v+w,v)
    for theta in [(1,1),(2,1),(3,1),(2,2),(1,1,1),(2,1,1),(1,1,1,1)]:
        l=sum(theta)+1
        for f in (0,1):
            yield (l+f,l)+theta

if __name__=='__main__':
    counts=Counter()
    for mu in examples():
        assert not schur(0,mu),mu
        assert schur(1,mu)==predict(mu),mu
        counts[len(mu)]+=1
    print("two identities by width",sorted(counts.items()))
    for mu in ((5,3,2,1),(5,3,2),(6,4,2,1),(6,4,1,1,1)):
        print(mu,"zero and first dimensions",sum(schur(0,mu).values()),sum(schur(1,mu).values()))
    assert schur(0,(5,3,2,1)) and schur(1,(5,3,2,1))!=predict((5,3,2,1))
    print("boundary failure confirmed")
