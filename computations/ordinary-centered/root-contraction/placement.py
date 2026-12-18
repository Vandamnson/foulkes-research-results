"""Independent coefficient evaluations for the exchanged site, affine u=(1,u).
Remove the forced fourth and cubic groups and their common factors.
Enumerate placements of all the remaining labels. Keep tags on the lower
sites, including all factors involving the extra site of the cubic group.
"""
from itertools import permutations,combinations
from math import prod, factorial
from functools import cache


def delta(v):
    return prod(y-x for x,y in combinations(v,2))


def sign(seq):
    return (-1)**sum(y<x for x,y in combinations(seq,2))


def trial(p,s,t,r,repair=False):
    assert s>=2 and t+r and (not repair or (t,r)==(2,0))
    a=p+s+t+r+2
    D=a-3
    H=0
    e=2 if t else 1
    b=3-e
    # If H is tagged separately, remaining low sites are 1..t+r-1
    n=t+r
    Q=list(range(4,4+t))
    V=list(range(20,20+r))
    C=[0,1]+list(range(30,30+s-2))
    out=Q+V+[0,0,1,1]
    powers=[2]*t+[1]*r
    cols=[list(range(t+r if k==1 else t if k==2 else 0))+
          [n+j for j in range(4) if j!=k-1] for k in range(1,5)]
    def L(x):return 1+2*x
    def F(u):return prod(u-c for c in C)
    def Htag(h,v):
        if repair:return L(h)**D * L(v[0])**p * (v[0]-h)
        return L(h)**(D+b)*prod(L(u)**(D-s) for u in v)
    def Rtag(R):
        # Symmetric, evaluates on x,y,y as [x,y]^2 L(x)^(D-2) L(y)^(2D-2)
        return sum((R[j]-R[i])**2*L(R[i])**(D-2)*L(R[j])**(D-2)*L(R[3-i-j])**D
                   for i,j in combinations(range(3),2))//2

    value=0
    for perm in permutations(range(n+4)):
        u=[out[i] for i in perm]
        z=u[-1]
        factor=F(z)*L(z)**p
        if not factor:continue
        factor*=prod(F(v)*(v-z) for v in u[1:n])
        if not factor:continue
        singles=u[max(t,1):n]
        factor*=delta(singles)*prod(L(v)**(a-1-s-len(singles)) for v in singles)
        factor*=Htag(u[H],u[1:t])*Rtag(u[n:n+3])
        if not factor:continue
        minors=[]
        for k,col in enumerate(cols,1):
            sites=[perm[i] for i in col]
            fixed=[i for i in range(n) if powers[i]>=k]
            if not set(fixed)<=set(sites):break
            terms={}
            left=[i for i in sites if i not in fixed]
            for i in left:
                if i<n:continue
                j,l=[z0 for z0 in left if z0!=i]
                terms[i]=sign([sites.index(m) for m in [j,l,i]+fixed])*(out[l]-out[j])
            minors.append(terms)
        if len(minors)!=4:continue
        value+=factor*sum(prod(d.get(i,0) for d,i in zip(minors,choice))
                          for choice in permutations(range(n,n+4)))

    expected=0
    for i,z in enumerate(Q if t else V):
        square=Q[:i]+Q[i+1:] if t else []
        single=V if t else V[:i]+V[i+1:]
        f=L(z)**p*prod(v-z for v in square+single)
        f*=prod(L(v)**(a-1-s-len(single)) for v in single)
        f*=delta(single)*((-1)**i if not t else 1)
        if t:
            if repair:
                f*=L(square[0])**p*(square[0]-z)
            else:
                f*=L(z)*prod(L(v)**(D-s) for v in square)
        else:
            f*=(1-z)**2*L(0)**2+z**2*L(1)**2
        expected+=f
    expected*=prod(F(v) for v in Q+V)*L(1)**(2*D-2)
    expected*= (32 if t else 16)*factorial(max(t-1,0))*factorial(r if t else r-1)
    assert abs(value)==abs(expected),(p,s,t,r,value,expected)
    assert (value==0)==((t,r)==(2,0) and not repair)
    return value


if __name__=="__main__":
    for profile in [(1,3,1,0),(1,2,2,0),(2,2,3,0),(1,2,0,1),
                    (2,3,0,2),(2,3,1,2),(3,2,2,1),(1,3,2,2)]:
        print(profile,trial(*profile))
        if profile[2:]==(2,0):print("after repair",trial(*profile,repair=True))
