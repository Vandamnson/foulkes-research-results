"""Exact parameter checks for the two comparisons in the proof."""
from collections import Counter

def cases():
    for r in range(4,20):
        for B in range(r+2,200):
            for h in range(r-1,1,-2):
                for i in range(1,h):
                    d=h-i
                    for k in range((r-h)*B-r+2,B+2*d-2):
                        if (k-r+h*B)%2:continue
                        v=(k-r+h*B)//2
                        n=v+1-i
                        S=n+B-1
                        assert r<=v and r*(B-1)-2*v<=r-2
                        assert 1<=d<n and S>=11 and k>=4
                        yield (r,B,h,i,d,k,n,S)

def certificate(r,B,h,i,d,k,n,S):
    m=k+B+i-1
    T=n+1
    e=n-d+1
    if k>=d:
        for u in range(1+(k-d)%2,k-d+2,2):
            L=n-h+3-u
            q0=L+T-S
            q=min(q0,S-1-m)
            q-=(q-q0)%2
            a,b=(1,1) if u<=2 else (u,d)
            if q>=1 and a*q>=b*m:
                assert d+u-1<=k<=S and (k-d-u+1)%2==0
                assert 1<=L<=S and T<=S and u<=e and m<=S
                assert q<=q0 and (q0-q)%2==0 and q+m<=S-1
                assert (S+q-m-((S-T)%2))%2==0
                return 'one step',u,q
    else:
        assert h==r-1
        K=B-k
        for u in range(1+(K-i)%2,K-i+2,2):
            q1=n-3*d+4-u-B
            q2=n-4*d+7-u-2*B
            if q2*u>=d*(d+1) and q2<=S-4 and m<=S-1:
                assert i+u-1<=K<=S and (K-i-u+1)%2==0
                assert 1<=T-u+1-d<=S and 1<=e-d<=S
                assert 1<=e<=S-1 and 1<=q1<=S-1
                assert T-u+1-d+e-d-S==q1 and q1+e-S+1==q2
                assert (q2-1-((S-T)%2)-((S-1-m)%2))%2==0
                return 'two steps',u,q2
    return 'residual',0,0

def residuals():
    return [a for a in cases() if certificate(*a)[0]=='residual']

if __name__=="__main__":
    counts=Counter()
    res=[]
    for a in cases():
        kind,u,q=certificate(*a)
        counts[kind]+=1
        if kind=='residual':
            res.append(a)
            assert a[2]==a[0]-1
    print("counts",sorted(counts.items()))
    print("residuals by rho",sorted(Counter(a[0] for a in res).items()))
    print("coordinate maxima",tuple(map(max,zip(*res))))
    assert len(res)==160
