"""Exact three-row ordinary increments and the two real saddle predictions."""
from functools import cache
from math import exp,expm1,log,prod,fsum
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'growing-height'))
from choice import lin
assert __debug__


def coefficients(f,n,m,k):
    # Simultaneously evaluate M_{n,f}, M_{n+1,f}. Distinguish the
    # positive-secondary count. Products are truncated at m+1 in U.
    L=m+2
    zero=[0]*L
    H={(0,0):[1]+zero[1:]}
    for r in range(1,k+1):
        for j in range(1,r+1):
            a=[0]*L
            for l in range(1,j+1):
                for gamma in range(1,r//l+1):
                    key=(r-l*gamma,j-l)
                    if key not in H or gamma>f:continue
                    old=H[key]
                    # multiply by sum_{i=0}^{f-gamma} U^{i*l}
                    end=(f-gamma+1)*l
                    for i in range(l):
                        value=0
                        for h in range(i,L,l):
                            value+=old[h]
                            if h>=end:value-=old[h-end]
                            a[h]+=value
            assert all(x%j==0 for x in a)
            H[r,j]=[x//j for x in a]
    G=[1]+zero[1:]
    A={}
    for i in range(n+2):
        if i:
            for t in range(i,L):G[t]+=G[t-i]
            for t in range(L-1,i+f-1,-1):G[t]-=G[t-i-f]
        if i>=n-k:A[i]=list(G)
    def coeff(s,r,j):
        return sum(sum(x*y for x,y in zip(H[j,d][:r+1],A[s-d][r::-1]))
                   for d in range(j+1) if (j,d) in H and d<=s)
    def mult(s):
        # (1-U)(1-V)(1-V/U)
        def f0(i):
            return coeff(s,i,k)-coeff(s,i,k-1)-coeff(s,i+1,k-1)+coeff(s,i+1,k-2)
        return f0(m)-f0(m-1)
    return mult(n),mult(n+1)


def log_saddle(a,m,k):
    # Count, axis and single secondary variable at the diagonal.
    target=(a+3/a,m+1,k)
    start=(1/a,1.35/m**.5,log(1+m**.5/(1.35*k)))
    theta=start
    for _ in range(50):
        t,p,q=theta
        g=r=s=V=B=C=D=E=F=0.
        for j in range(a+1):
            if q*j>58:break
            jg=jr=jv=jd=jb=0.
            for i in range(a+1-j):
                w=1/expm1(t+p*i+q*j)
                var=w*(1+w)
                jg+=w
                jr+=i*w
                jv+=var
                jb+=i*var
                jd+=i*i*var
            g+=jg
            r+=jr
            s+=j*jg
            V+=jv
            B+=jb
            C+=j*jv
            D+=jd
            E+=j*jb
            F+=j*j*jv
        err=[x-y for x,y in zip((g,r,s),target)]
        if max(abs(x/y) for x,y in zip(err,target))<1.e-11:
            return theta
        dt=lin([[V,B,C],[B,D,E],[C,E,F]],err)
        scale=min([1.]+[-.55*x/y for x,y in zip(theta,dt) if y<0])
        theta=[x+scale*y for x,y in zip(theta,dt)]
    raise AssertionError((a,m,k,theta,err))


def compare(a,m,k):
    base,t=coefficients(a,a,m,k)
    s=coefficients(a+1,a,m,k)[0]
    assert t>s>=base>0
    if a<30:
        from increments_check import direct
        assert [direct(n,f,m,(k,)) for n,f in [(a,a),(a+1,a),(a,a+1)]]==[base,t,s]
    ct,p,q=log_saddle(a,m,k)
    assert ct>0 and q>p>0
    u=exp(-p)
    C0=1/(-expm1(-q))
    Cplus=1/prod(-expm1(-j*q) for j in range(1,150))
    x=(t-base)/base/(u**(a+1)*Cplus)
    y=(s-base)/base/(u**(a+1)*C0)
    print(a,m,k,'%.7f %.6f %.6f %.6f %.6f'%
          (-expm1(-ct),Cplus/C0,x,y,(t-base)/(s-base)),flush=True)
    return base,t-base,s-base


if __name__=='__main__':
    print('a m k  1-z  Cplus/C0  actual/predicted-site  actual/predicted-degree  site/degree')
    for a,m,k in [(12,22,4),(18,35,5),(24,50,5)]+[
        (a,round(1.93*(a/(1.5*log(a)))**2),round(.27*a/(1.5*log(a))))
        for a in (64,128,256,512)]:
        b,x,y=compare(a,m,k)
    print('Last exact base',b)
    print('Last exact site increment',x)
    print('Last exact degree increment',y)

