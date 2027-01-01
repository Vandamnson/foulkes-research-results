"""Direct checks of the full signed first-width correction, including repeated rows."""
from formula import *
def wall(a,b,lam,j,R):
    A,B,*nu=lam
    nu=tuple(nu)
    if len(nu)>1 and not nu[-1]:return
    p=sum(nu)
    v=nu[0]
    C=j*(j-1)//2
    M=sum(max(a-2*i,0) for i in range(j))
    if A-B<M-1 or B-v<C-1 or v!=b-j+2:return
    x=B-j*b
    cap=tuple(r+len(nu)-1-i for i,r in enumerate(nu))
    S=F(a,b,lam,False,j)
    formal=0
    for k in range(a-j):
        u=x-k*b-k*(k+1)//2
        I=source(a,j,k,cap,max(0,u))
        formal+=(-1)**k*coeff(I,u,nu)
    t=nu.count(v)
    extra=0
    for r in range(1,min(t,a)+1):
        if r>1 and v%2==0:continue
        arg=(A-a*j+C+r,B-C+r)+nu[r:]
        val=P(a-r,b-j,arg,False)
        if val:R['nonzero correction at r',r]+=1
        extra+=(-1)**(j+r+1)*val
    assert S==formal+extra,(a,b,lam,j,S,formal,extra)
    if t<j and B+sum(nu[:j-1])<j*b-C:assert formal==0
    R['checked order',j]+=1
    R['repeated first row',j]+=int(t>1)
    R['negative source',j]+=int(S<0)
    R['nonzero formal',j]+=int(bool(formal))
def partitions_no_ones(n,cap):
    L=[1]+[0]*n
    for i in range(2,cap+1):
        for d in range(i,n+1):L[d]+=L[d-i]
    return L[n]
def binary_rectangle(n,d,m):
    # Count monomials with exactly n slots, including scalar slots.
    Z=[[0]*(m+1) for _ in range(n+1)]
    Z[0][0]=1
    for v in range(d+1):
        for t in range(1,n+1):
            for u in range(v,m+1):
                Z[t][u]+=Z[t-1][u-v]
    return Z[n][m]-Z[n][m-1]
if __name__=='__main__':
    R=Counter()
    for a,b,h in [(4,6,3),(5,8,3),(6,8,3),(7,9,3),(8,9,3),(4,5,4),(5,6,4),(5,7,4),(6,7,4)]:
        for lam in partitions(a*b,h):
            for j in range(2,min(a-1,6)+1):wall(a,b,lam,j,R)
        print('checked',a,b,h,flush=True)
        for z in (P,F,pleth,source,target,center):z.cache_clear()
    for k,v in sorted(R.items()):print(*k,v)
    for j in [8,10,12,16,20,30]:
        a,b,p=2*j+3,2*j+4,j+6
        B=p+j*(j-1)//2
        assert j*(b-p)>B
        assert B+p<j*b-j*(j-1)//2
        cap=j+4
        shape=((2*j+2)*cap-j-7,j+7)
        S=binary_rectangle(2*j+2,cap,j+7)
        if j<=12:assert S==P(2*j+2,cap,shape,False)
        assert S==partitions_no_ones(j+7,cap)>0
        print('binary residual',j,a,b,(a*b-B-p,B,p),S,flush=True)
        P.cache_clear();pleth.cache_clear()
