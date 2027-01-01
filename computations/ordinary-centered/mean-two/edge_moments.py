"""Compute ranks, first moments and second moments of the genuine free summands at p=2m."""
from functools import cache
from math import comb, factorial, prod
from ranksweep import choose,determinant,interpolated,sweep

assert __debug__

def exact(a,b):
    x,y=divmod(a,b)
    assert not y
    return x

def shapes(m,t):
    if not m:
        yield ()
        return
    for h in range(min(m,t),0,-1):
        for pt in shapes(m-h,h):
            yield (h,)+pt

def nu_of(rho):
    return tuple(t+1 for t in rho)+(1,)*(sum(rho)-len(rho))

def sign(eta):
    return (-1)**eta

def H(n,d):
    return comb(n+d-1,d) if d>=0 else 0

def schur(rho,a):
    if not rho:return 1
    n=len(rho)
    if n==1:return a[rho[0]]
    row=[[a[k-i+j] if k+j>=i else 0 for j in range(n)] for i,k in enumerate(rho)]
    return determinant(row)

def dim(rho,n):
    return schur(rho,[H(n,d) for d in range(1+sum(rho))])

@cache
def cycles(N,m):
    # spectral complete function series for each conjugacy class on sum-zero coordinates
    res=[]
    for part in shapes(N,N):
        h=[1,-1]+[0]*(m-1)
        z=1
        for i,r in enumerate(part):
            z*=r*(part[:i].count(r)+1)
            for d in range(r,m+1):h[d]+=h[d-r]
        mult=factorial(N)//z
        res.append((mult,h))
    return res

def incs(rho):
    m=sum(rho)
    result={}
    prev=0
    for M in range(2,m+1):
        if M<=len(rho):continue
        num=sum(a*schur(rho,h) for a,h in cycles(M,m))
        val,rem=divmod(num,factorial(M))
        assert not rem and val>=prev
        if val>prev:result[M]=val-prev
        prev=val
    return result


def minimum(rho):
    m=sum(rho)
    s=m+2
    R=dim(rho,m)
    q=rho[0]
    def marker(i,z):
        a=[H(m-i,t) for t in range(m+1)]
        for t in range(i,m+1):
            a[t]+=z*a[t-i]
        return schur(rho,a)
    def casimir():
        twist=m*m-1
        kappa2=sum(h*(h+1-2*(i+1)) for i,h in enumerate(rho))
        return exact(R*(m**3+kappa2*m-m*m),m*twist)
    D=casimir()
    tr=marker(2,1)
    C2=interpolated([marker(2,z) for z in range(q+1)])[1]
    B=R+exact((m-1)*D,m)
    T=exact((s-1)*(R-tr),2)-R
    J=3*s*((s-1)*T+B+(s-1)*C2)+4*comb(s,3)*(marker(3,1)-R)-6*D
    return s,R,T,J

def residual(row,e,m):
    s,A,T,J=row
    r=s-m-1
    assert r>=2
    for M,f in e.items():
        if M<=r:continue
        for h in range(r,M+1):
            t=h*(s-M+1)-m-r
            if h==r:
                t=max(0,-t)
                coeff=1
            else:
                coeff=sign(h-r-1)
            weight=f*coeff*t*comb(M,h)
            A-=weight
            T-=weight*h
            J-=weight*(t*t-1+h*(M-h)*(M+1)+3*s*h*h)
    assert min(A,T,J)>=0,(row,e,A,T,J)
    return s,A,T,J

def gap(row):
    s,A,T,J=row
    return 12*s*s*(T-2*A)-J


def check_small(m):
    count=sites=0
    for rho in shapes(m,m):
        if rho[0]<4:continue
        count+=1
        nu=nu_of(rho)
        e=incs(rho)
        first=minimum(rho)
        assert gap(first)>=0,(rho,first)
        sites+=1
        for row in sweep(nu)[1:]:
            free=residual(row,e,m)
            assert gap(free)>=0,(rho,free)
            sites+=1
    print(m,count,sites,flush=True)
    cycles.cache_clear()

if __name__=="__main__":
    for m in range(9,19):
        check_small(m)


def near_sweep(rho):
    nu=nu_of(rho)
    m=len(nu)
    p=sum(nu)
    q=nu[0]
    mu=[sum(k>=b for k in nu) for b in range(1,q+1)]
    @cache
    def value(n,i,z):
        # s_nu at virtual n ones and an i-cycle marked by z
        # i=0 inserts a second-order Casimir weight via differentiation
        def elt(d):
            if i:
                return choose(n,d)-(-1)**i*z*choose(n,d-i)
            return choose(n,d)+z*sum((-1)**(r-1)*r*choose(n,d-r) for r in range(1,d+1))
        b=[elt(d) for d in range(m+q)]
        return determinant([[b[k-a+c] if k+c>=a else 0 for c in range(q)]
                            for a,k in enumerate(mu)])
    @cache
    def eval_row(h):
        n=h-2
        # The determinant has degree at most q in z
        R=value(n,1,0)
        C,D,E=[interpolated([value(n,i,z-int(i==0)) for z in range(q+1)]) for i in (0,1,2)]
        return R,C[1],D[1]-D[0]+R,D[2]-D[1]+D[0]-R,E[0]-R,E[1]-E[0]+R,value(n,3,1)-R
    def ev(h,k):
        return sum((-1)**(h-i)*comb(h,i)*eval_row(i)[k] for i in (*range(0,4),*range(m-1,h+1)))
    out=[]
    for s in range(m+3,m+4+int(len(rho)==1)):
        R=ev(s,0)
        assert (s-1)*(R+ev(s-2,4))%2==0
        T=(s-1)*(R+ev(s-2,4))//2-ev(s-1,2)
        M3=3*s*((s-1)*T+ev(s-1,3)-(s-1)*ev(s-2,5))+4*comb(s,3)*(ev(s-3,6)-R)-6*ev(s,1)
        assert R>0 and M3>=0,(nu,s,R,T,M3)
        out.append((s,R,T,M3))
    return out


def check_near(m):
    count=0
    for rho in [(m,),(m-1,1),(m-2,2),(m-2,1,1)]:
        e=incs(rho)
        for row in near_sweep(rho):
            free=residual(row,e,m)
            assert gap(free)>=0,(rho,free)
            count+=1
    print("near",m,count,flush=True)
    cycles.cache_clear()

if __name__=="__main__":
    for m in range(19,32):check_near(m)
