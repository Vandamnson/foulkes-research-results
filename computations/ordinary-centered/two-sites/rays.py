"""Exact low-degree quasipolynomials for the three narrow families."""
from strips import lists
from itertools import combinations
from math import lcm
from functools import cache

@cache
def values(mode,u,b,L):
    S=u+b
    n=S-mode
    d=n*L+(b*(u-1) if mode==0 else u*b)
    w=[0]*(d//2+1)
    for side in range(2):
        I,J=lists(mode,u,b,side)
        h=(d-len(I)*L-sum(I)+sum(J))//2
        a=[1]+[0]*(d//2-h)
        J.remove(1)
        for j in J:
            for k in range(j,len(a)):a[k]+=a[k-j]
        for j in I:
            for k in range(len(a)-1,L+j-1,-1):a[k]-=a[k-L-j]
        for k,c in enumerate(a):w[h+k]+=c*(-1)**side
    if d%2==0:w[-1]+=w[-2]
    return w

def run(mode,u,b):
    S=u+b
    n=S-mode
    alpha=b*(u-1) if mode==0 else u*b
    steps={(0,0),(n,alpha),(n,alpha+1)}
    P=1
    for side in range(2):
        I,J=lists(mode,u,b,side)
        P=lcm(P,*J)
        h=alpha-sum(I)+sum(J)
        for j in range(len(I)+1):
            for sub in combinations(I,j):
                for extra in (0,2):steps.add((n-len(I)+2*j,h+2*sum(sub)+extra))
    pieces=0
    for L in range(501-S,501-S+2*P):
        if mode==0 and (L-u)%2==0:continue
        for k in range(P):
            cuts=sorted({((a*L+h-2*k+2*P-1)//(2*P),a) for a,h in steps})
            assert all(a[1]<=c[1] for a,c in zip(cuts,cuts[1:]))
            lo=cuts.index((0,0))
            hi=cuts.index(((n*L+alpha-2*k)//(2*P)+1,n))
            assert lo<hi
            def test(a,i):return values(mode,u,b,L+2*P*a)[k+P*i]
            for (p,m),(q,s) in zip(cuts[lo:hi],cuts[lo+1:hi+1]):
                for i in range(p,q):
                    f,g,h=[test(a,i+m*a) for a in range(3)]
                    assert min(f,g-f,h-2*g+f)>=0
                    pieces+=1
                for j in range(s-m):
                    def sample(x,y):
                        a=1+x+y
                        return test(a,q+m*a+j+(s-m)*x)
                    f=sample(0,0)
                    g,h=sample(1,0),sample(0,1)
                    assert min(f,g-f,h-f,sample(2,0)-2*g+f,sample(0,2)-2*h+f,
                               sample(1,1)-g-h+f)>=0
                    pieces+=1
    print("mode",mode,"u",u,"B",b,"period",P,"pieces",pieces)

if __name__=="__main__":
    for task in ((0,1,2),(0,2,2),(1,1,4)):run(*task)
