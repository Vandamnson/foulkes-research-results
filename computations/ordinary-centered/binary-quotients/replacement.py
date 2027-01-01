from math import comb,prod
from fractions import Fraction


def fall(x,k):
    return prod(range(x-k+1,x+1))

def coeff(n,m,k,i,j):
    return sum((-1)**h*comb(k,h)*fall(n-i,k-h)*fall(i,h)*fall(j,k-h)*fall(m-j,h)
         for h in range(max(0,k-j,k+i-n),min(k,i,m-j)+1))


def trans(n,m,k,a,b):
    out=[0]*(n+m-2*k+1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y and 0<=i+j-k<len(out):
                    out[i+j-k]+=x*y*coeff(n,m,k,i,j)
    return out



def test_expansion(r):
    n=2*r+1
    H=[0]*(r-1)+[1,2,1]+[0]*r
    q=trans(n,n,n-1,H,H)
    s=trans(n,n,n-3,H,H)
    from math import factorial as fac
    a=(-1)**r*comb(2*r,r)*(fac(r+1)*fac(r))**2
    b=(-1)**(r-1)*comb(2*r-2,r-1)*(fac(r+2)*fac(r-1)//6)**2
    q=[Fraction(x,a) for x in q]
    s=[Fraction(x,b) for x in s]
    assert q==[Fraction(2*r,r+1),Fraction(4,r+1),1]
    assert s==[1,Fraction(12,r+2),Fraction(6*(r*r+5),(r+1)*(r+2)),
                 Fraction(24*r,(r+1)*(r+2)),Fraction(3*r,r+2),0,0]
    k=trans(6,2,2,s,q)
    p=trans(4,2,1,k,q)
    assert p[0]==Fraction(-960*(r-2)*(r-1)*(r+3),(r+1)**3*(r+2))


def mul(p,q):
    a=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            a[i+j]+=x*y
    return a


def rema(p,h):
    assert h[-1]==1
    p=list(p)
    while len(p)>=len(h):
        t=p[-1]
        for i,x in enumerate(reversed(h)):
            p[-1-i]-=x*t
        p.pop()
    return p


def value(p,t):
    return sum(x*t**i for i,x in enumerate(p))


def matrix_rank(cols):
    """Integer column elimination divided by content after each step."""
    from math import gcd
    pivots={}
    for v in cols:
        for j in range(len(v)):
            if not v[j]:continue
            if j not in pivots:
                pivots[j]=v
                break
            w=pivots[j]
            v=[w[j]*x-v[j]*y for x,y in zip(v,w)]
            d=gcd(*v)
            if d:v=[x//d for x in v]
    return len(pivots)


def sample(r):
    n=2*r+1
    m=n-1
    c=0
    zs=list(range(1,r+1))
    g=[1]
    for z in zs:g=mul(g,[-z,1])
    H=mul([-c,1],mul(g,g))
    q=trans(n,n,n-1,H,H)
    s=trans(n,n,n-3,H,H)
    G=trans(4,2,1,trans(6,2,2,s,q),q)
    for _ in range(r-3):G=mul(G,q)
    U=trans(n-3,n,1,G,H)
    assert len(U)==2*n-4
    obstruction=Fraction(value(G,c),value(g,c)**2)
    for z in zs:
        w=(z-c)*prod(z-u for u in zs if u!=z)
        obstruction+=Fraction(2*value(G,z),w*w)
    D=[rema(trans(m,n,2,[0]*i+[1]+[0]*(m-i),H),H) for i in range(m+1)]
    assert matrix_rank(D)==n-1
    full=matrix_rank(D+[rema(U,H)])
    assert bool(obstruction)==(full==n)
    assert full==n-int(n==7)
    print("n",n,"original",n-1,"augmented",full,"obstruction sign",
          int(obstruction>0)-int(obstruction<0))


if __name__=="__main__":
    for r in range(3,201):
        test_expansion(r)
    print("Coefficient expansions",198)
    for r in range(3,17):
        sample(r)
