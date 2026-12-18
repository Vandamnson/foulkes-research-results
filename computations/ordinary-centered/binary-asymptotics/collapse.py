"""Check the collapsed formula against all weights of Shifted (4)."""
from collections import Counter
from functools import cache
from operators import G
from cluster import add,mul,wedge
from full import clean,ordinary


# Determinants and summands from super-characters/shifted.py.
@cache
def schur(i,p,r):
    # S_(r-i-1,p-i) U_i
    return clean(add(mul(G(i,r-i-1),G(i,p-i)),mul(G(i,r-i),G(i,p-i-1)),-1))

@cache
def ext(i,u,v):
    # transverse (u,v) in exterior algebra of U_(i-3) tensor E
    return clean(add(mul(wedge(i-3,u),wedge(i-3,v)),mul(wedge(i-3,u+1),wedge(i-3,v-1)),-1))

def summands(a,b,m,n):
    # transverse highest weight (m,n)
    for k in range(1,n+1):
        for j in range(min(b-a,k)):
            p=a-k+j+1
            r=b-j
            for i in range(m-k+2,p+1):
                shift=2*p*r-a*b-i*(a+b-m-n)
                term=mul(mul(schur(i,p,r),G(i-2,k)),ext(i,m-k,n-k))
                if term:yield k,j,i,shift,term

def pieces(a,b,m,n):
    d=b-a
    x=a-m-1
    y=b-m-1
    for k in range(1,n+1):
        for j in range(min(d,k)):
            p=a-k+j+1
            r=b-j
            if k==1:
                for h in range(min(x,n-1)+1):
                    C=(n-1)*(m+1)-h
                    yield (k,j,h),C,[(b,x-h),(m,y-h),(m-n+1+h,n-1-h),(b-1-h,h)],[d,m-n+1],[a]
            else:
                L=n-k+1
                for h in range(min(k-2,x+j)+1):
                    C=p*r-a*b+(n-1)*(m-k+2+h)
                    U=x+j-h
                    V=y+k-j-1-h
                    assert min(U,V)>=0
                    yield (k,j,h),C,[(r-L,U),(m-k+1+h,V),(p-L,n-k),(m-k+1,h),(m-k+2+h,k-2-h)],[r-p,m-n+1],[k,k-1]


def product(factors):
    out=(1,)
    for v in factors:out=mul(out,v)
    return out


def add_at(acc,v,C):
    for i,w in enumerate(v):acc[C+len(v)-1-2*i]+=w


def compare(a,b,m,n):
    old=Counter()
    combined=Counter()
    new=Counter()
    count=0
    indices=set()
    for k,j,i,C,v in summands(a,b,m,n):
        den=[a] if k==1 else [k,k-1]
        t=product([v]+[(1,)*l for l in den])
        for l,w in enumerate(t):old[k,j,C+len(t)-1-2*l]+=w
        add_at(combined,v,C)
        indices.add((k,j))
    for (k,j,h),C,rects,num,den in pieces(a,b,m,n):
        assert den==([a] if k==1 else [k,k-1])
        assert (k,j) in indices
        assert min(num+den)>0 and all(min(u,v)>=0 for u,v in rects)
        z=product([G(u,v) for u,v in rects]+[(1,)*l for l in num])
        D=len(z)-1-sum(l-1 for l in den)
        assert (D+C-a*b+m+n)%2==0
        for l,w in enumerate(z):new[k,j,C+len(z)-1-2*l]+=w
        count+=1
    assert old==new,(a,b,m,n)
    assert all(w==combined[-i] for i,w in combined.items())
    nu=(2,)*n+(1,)*(m-n)
    cycle=a<=8 and b<=11
    if cycle:top,bot=ordinary(b,a,nu),ordinary(a,b,nu)
    shapes=0
    for B in range(2,(a*b-m-n)//2+1):
        s=a*b-m-n-2*B
        val=combined[s]-combined[s+2]
        assert val>=0,(a,b,m,n,B)
        if cycle:assert val==top[B]-top[B-1]-bot[B]+bot[B-1],(a,b,m,n,B)
        shapes+=1
    return (1,len(indices),count,shapes,shapes if cycle else 0)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    totals=[0]*5
    for a in range(3,13):
        for b in range(a+1,a+7):
            for m in range(1,a-1):
                for n in range(1,m+1):
                    z=compare(a,b,m,n)
                    totals=[i+j for i,j in zip(totals,z)]
    print('profiles, group identities, collapsed terms, dominant coefficients, independent cycle checks')
    print(*totals)

