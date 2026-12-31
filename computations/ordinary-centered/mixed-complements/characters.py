"""Finite character identities in Proof.md. Standard library only."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import prod
from fractions import Fraction as Q


def parts(n,r,b=None):
    if not r:
        if n==0: yield ()
        return
    if b is None: b=n
    for h in range(min(n,b),(n+r-1)//r-1,-1):
        for tail in parts(n-h,r-1,h):
            yield (h,)+tail


def comp(n,r):
    if not r:
        if not n: yield ()
        return
    for h in range(n+1):
        for tail in comp(n-h,r-1):
            yield (h,)+tail


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def trim(x):
    return tuple(i for i in x if i)


def dual(x):
    return tuple(sum(i>=j for i in x) for j in range(1,max(x,default=0)+1))


def mul(A,B):
    z=Counter()
    for a,v in A.items():
        for b,w in B.items(): z[add(a,b)]+=v*w
    return Counter({x:y for x,y in z.items() if y})


def unit(r):
    return Counter({(0,)*r:1})


def weyl(A,n,k,r):
    ret=A
    for j,l in ((0,n),(n,k),(n+k,r)):
        for i in range(j,j+l):
            for h in range(i+1,j+l):
                t=tuple((i0==h)-(i0==i) for i0 in range(n+k+r))
                ret=mul(ret,Counter({(0,)*(n+k+r):1,t:-1}))
    return ret


def mon(s,n,k,r):
    for y in product(range(2),repeat=k):
        if sum(y)>s: continue
        for v in comp(s-sum(y),n+r):
            yield v[:n]+y+v[n:],sum(y)%2


def powers(weights,total,m):
    powers=[unit(m)]+[Counter() for _ in range(total)]
    for wt,alt,num in weights:
        assert len(wt)==m
        for j in (range(total,0,-1) if alt else range(1,total+1)):
            for u,c in powers[j-1].items():
                powers[j][add(u,wt)]+=num*c
    return powers


def hook_fits(l,n,k):
    return len(l)<=n or l[n]<=k


@lru_cache(None)
def HS(l,n,k):
    """Hook Schur by deleting the last ordinary or exterior letter."""
    if n+k==0: return Counter() if l else unit(0)
    if not hook_fits(l,n,k): return Counter()
    if k:
        choices=[range(max(0,x-1),x+1) for x in l]
    else:
        choices=[range(y,x+1) for x,y in zip(l,l[1:]+(0,))]
    z=Counter()
    for lo in product(*choices):
        if tuple(sorted(lo,reverse=True))!=lo: continue
        sub=HS(trim(lo),n-(k==0),max(0,k-1))
        size=sum(l)-sum(lo)
        for w,u in sub.items():
            z[w+(size,)]+=u
    return z


def typical_quotient(A,n,k,r):
    by_z=defaultdict(Counter)
    for w,c in A.items():
        by_z[w[n+k:]][w[:n+k]]=c
    out=Counter()
    typical=atypical=0
    P=unit(n+k)
    for i in range(n):
        for j in range(k):
            w=tuple((h==n+j)-(h==i) for h in range(n+k))
            P=mul(P,{(0,)*(n+k):1,w:1})
    for z,C in by_z.items():
        while C:
            leading=max(C)
            c=C[leading]
            rho,omega=leading[:n],leading[n:]
            assert c>0 and sorted(rho,reverse=True)==list(rho)
            assert sorted(omega,reverse=True)==list(omega)
            xi=trim(rho+dual(omega))
            assert len(trim(omega))<=rho[-1]
            hs=HS(xi,n,k)
            assert max(hs)==leading and hs[leading]==1
            for w,t in hs.items():
                C[w]-=c*t
                assert C[w]>=0
                if C[w]==0: del C[w]
            if rho[-1]<k:
                atypical+=1
                continue
            typical+=1
            q=Counter()
            for a,b in HS(trim(rho),n,0).items():
                for d,e in HS(trim(omega),k,0).items():
                    q[a+d]+=b*e
                    out[a+d+z]+=b*e*c
            assert mul(P,q)==hs
    return out,typical,atypical


def compare_character(s,b,n,k,r,ext,limit):
    N=n+k+r
    Y=mon(s,n,k,r)
    A=powers(((w,ext^alt,1) for w,alt in Y),b,N)[b]
    A=Counter({w:c for w,c in A.items() if sum(w[n+k:])<=limit})
    Q0,typical,atypical=typical_quotient(A,n,k,r)
    cross=[]
    for j in range(n+k):
        for i in range(n+k,N):
            a=tuple((l==i)-(l==j) for l in range(N))
            cross.append((a,j<n,-1))
    corr=powers(cross,limit,N)
    Z=Counter()
    for j,Qj in enumerate(corr):
        for w,c in mul(Q0,Qj).items():
            if sum(w[n+k:])<=limit: Z[w]+=c
    Z=weyl(Z,n,k,r)
    tests=positive=corner=corner_positive=0
    # Direct character in a sufficiently large ordinary alphabet.
    for theta in parts(s*b,b):
        rho=(theta+(0,)*n)[:n]
        nu=(dual(theta[n:])+(0,)*k)[:k]
        zeta=tuple(max(0,v-k) for v in theta[n:])
        B=sum(zeta)
        if B>limit or rho[-1]<=k+B or (k and nu[-1]<=B): continue
        if len(trim(zeta))>r: continue
        direct=ordinary(s,b,len(trim(theta)),ext)
        got=Z[rho+nu+(trim(zeta)+(0,)*r)[:r]]
        assert got==direct[trim(theta)],(s,b,n,k,r,ext,theta,got,direct[trim(theta)])
        tests+=1
        positive+=int(got!=0)
        corner+=int(B>0)
        corner_positive+=int(got!=0 and B>0)
    return tests,positive,corner,corner_positive,typical,atypical


@lru_cache(None)
def ordinary(s,b,N,ext):
    V=powers(((a,ext,1) for a in comp(s,N)),b,N)[b]
    # Positive and negative alternant contributions by permutations.
    from itertools import permutations
    perms=[(p,(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:]))
           for p in permutations(range(N))]
    return {t:sum(sign*V[tuple(x+p[i]-i for i,x in enumerate(t))]
                  for p,sign in perms) for t in parts(s*b,N)}


def insertions(s,x,y,r,ext,limit):
    n,k=len(x),len(y)
    A=[]
    maxlabel=H=0
    for w,alt in mon(s,n,k,r):
        p=sum(w[n+k:])
        wt=prod(t**a for t,a in zip(x+y,w[:n+k]))
        if p:
            A.append((w[n+k:],ext^alt,wt))
            if p==1:
                H+=wt
                maxlabel=max(maxlabel,wt)
    H=Q(H,r)
    F=powers(A,limit,r)
    def shear(weights,ext):
        terms=[]
        for w in weights:
            for i in range(r):
                terms.append((tuple(int(j==i) for j in range(r)),ext,Q(1,w)))
        return powers(terms,limit,r)
    E=shear(x,1)
    G=shear(y,0)
    e=sum(Q(1,w) for w in x)
    g=sum(Q(1,w) for w in y)
    ans=nonzero=both=0
    syms=[weyl(f,0,0,r) for f in F]
    for p,i,j in product(range(limit+1),repeat=3):
        if p+i+j>limit or not i+j: continue
        w=weyl(mul(mul(F[p],E[i]),G[j]),0,0,r)
        for B in range(p+i+j,limit+1):
            if B*maxlabel>=H: continue
            for beta in parts(B,r):
                d1=w[beta]
                d2=syms[p+i+j][beta]
                assert 0<=d1 and 0<=d2
                assert d1*(H-B*maxlabel)**(i+j)<=d2*(B*e)**i*(B*g)**j
                ans+=1
                nonzero+=int(d1!=0)
                both+=int(i*j!=0 and d1!=0)
    return ans,nonzero,both

if __name__=="__main__":
    totals=[0]*6
    cases=(
        (3,4,2,0,2,2),(4,4,1,1,2,2),(3,5,2,1,1,1),
        (3,4,1,2,1,1),(4,5,2,1,2,2),(4,5,2,2,1,1),
        (4,5,1,2,2,2),(3,5,3,1,1,1))
    for args in cases:
        for ext in (0,1):
            s,b,n,k,r,limit=args
            vals=compare_character(s,b,n,k,r,ext,limit)
            print("s b n k r exterior",s,b,n,k,r,ext,vals)
            totals=[x+y for x,y in zip(totals,vals)]
    print("labels, positive, southeast, southeast positive, typical, atypical",totals)
    ins=[0]*3
    for x,y in (((3,2,1),(4,2)),((2,2),(2,1)),((3,3,2),()),((1,1),(2,2,1))):
        for s,ext in product((2,3,4),(0,1)):
            vals=insertions(s,x,y,2,ext,4)
            ins=[x+y for x,y in zip(ins,vals)]
    print("weighted insertions, nonzero, both cross factors nonzero",ins)
