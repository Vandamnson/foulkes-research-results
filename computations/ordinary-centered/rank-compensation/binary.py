"""Exact finite verification of the binary coefficient bound."""
from math import isqrt
def row(n,K):
    g=[1]
    for k in range(1,K+1):
        last=n*k//2
        # Recover the right half of G(n,k-1) by symmetry.
        deg=n*(k-1)
        x=g+g[(deg-1)//2::-1] if deg else [1]
        x=x[:last+1]+[0]*max(0,last-deg)
        for i in range(last,n+k-1,-1):x[i]-=x[i-n-k]
        for i in range(k,last+1):x[i]+=x[i-k]
        g=x
        yield k,g

def test(s):
    n=s-1
    g0=n//6+1
    count=0
    for k,g in row(n,s+1):
        t=k-3
        if t<3:continue
        top=n*k+t+1
        def weight(i):
            return g[min(i,n*k-i)] if 0<=i<=n*k else 0
        for j in range(top%2,isqrt(12*s*s*(t-2))+1,2):
            r=(top-j)//2
            lhs=weight(r)-weight(r-t-2)
            rhs=g0*(j+1)*(12*s*s*(t-2)-j*(j+2))
            count+=1
            assert lhs*12*s*s>=rhs,(s,t,j)
    return count

def small(l):
    K=100000 if l<=7 else 5000
    count=0
    for n in range(200,601):
        g=list(row(n,l))[-1][1]
        for e in range(l*n%2,(l-2)*n+21,2):
            i=(l*n-e)//2
            assert (g[i]-g[i-1])*K>=(e+1)*n**3
            count+=1
    return count

if __name__=="__main__":
    for n in range(4,40):
        g=list(row(n,4))[-1][1]
        assert g[-1]-g[-2]==sum(1 for j in range(n//3+1) if (n-3*j)%2==0)
    print("quartic initial values 4 through 39 agree")
    for l in (6,7,8,9):
        print("fixed degree",l,"tests",small(l))
    count=0
    for s in range(11,201):
        count+=test(s)
        if s%25==0:print("through",s,"tests",count)
