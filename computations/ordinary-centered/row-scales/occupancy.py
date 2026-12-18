"""Finite saddle diagnostics via geometric occupancies, without using cycle expansion."""
from math import pi,log,exp,prod,comb
from itertools import permutations
from functools import cache
import numpy as np
from scipy.linalg import helmert
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'rectangular-labels'))
from cycle import alpha
assert __debug__


def exact(n,d):
    # Keep both smaller weight variables through half the total, for
    # arbitrary rank-three labels. The remaining exponent is determined.
    bits=comb(comb(d+2,2)+n-1,n).bit_length()
    H=n*d//2+2
    mask=(1<<(bits*(H+1)))-1
    field=(1<<bits)-1
    grid=[[0]*(H+1) for _ in range(n+1)]
    grid[0][0]=1
    for y in range(d+1):
        for x in range(d-y+1):
            for j in range(1,n+1):
                old,new=grid[j-1],grid[j]
                for v in range(y,min(H,(j-1)*d+y)+1):
                    new[v]+=(old[v-y]<<(bits*x))&mask
    def coefficient(lam):
        val=0
        for p in permutations(range(3)):
            y=lam[1]+p[1]-1
            x=lam[2]+p[2]-2
            if x<0 or y<0: continue
            assert x<=H and y<=H
            s=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            val+=s*((grid[n][y]>>(bits*x))&field)
        assert val>=0
        return val
    return coefficient


def model(n,d,lam,h):
    r=len(lam)
    P=np.zeros((r,r-1))
    if h>1: P[:h,:h-1]=helmert(h).T
    P[h:,h-1:]=np.eye(r-h)
    assert np.linalg.norm(P.T@P-np.eye(r-1))<1e-12
    rows=np.array(alpha(d,r),float)
    M=np.column_stack((np.ones(len(rows)),rows@P))
    target=np.r_[n,(np.array(lam)+np.arange(r-1,-1,-1))@P]
    u=np.r_[log(n/(len(rows)+n)),np.zeros(r-1)]
    def evaluate(t):
        q=M@t
        if max(q)>=0: return None
        m=1/np.expm1(-q)
        value=-np.log(-np.expm1(q)).sum()-target@t
        err=m@M-target
        B=(M.T*(m*(1+m)))@M
        return value,err,B
    for _ in range(70):
        val,g,B=evaluate(u)
        if np.linalg.norm(g)<1e-9: break
        v=np.linalg.solve(B,g)
        for i in range(40):
            step=2.**(-i)
            new=evaluate(u-step*v)
            if new and (new[0]<=val-.05*step*(g@v) or np.linalg.norm(new[1])<1e-9):
                u-=step*v
                break
        else: raise AssertionError('line search')
    assert np.linalg.norm(g)<1e-8
    t=P@u[1:]
    assert np.all(t[:-1]>t[1:]),(n,d,lam,h,t)
    delta=prod(exp(t[j])*np.expm1(t[i]-t[j]) for i in range(r) for j in range(i+1,r))
    ans=val+log(delta)+.5*(log(h)-r*log(2*pi)-np.linalg.slogdet(B)[1])
    return ans,t,u[0],val


def run():
    print(' a    h    label at a(a+1)       S/main     T/main     T/S')
    for a in (6,10,14,18):
        b=a+1
        N=a*b
        s=exact(a,b)
        t=exact(b,a)
        j=round(.42*a**1.5)
        k=round(.45*a**1.75)
        for h,tail in [(3,(N//3,N//3)),(2,((N-j)//2,j)),(1,(k,k))]:
            lam=(N-sum(tail),)+tail
            S,T=s(lam),t(lam)
            assert T>=S>0
            left=model(a,b,lam,h)
            right=model(b,a,lam,h)
            # Convexity bound at the target tilt with one extra degree.
            Q=np.array(alpha(b,3))@right[1]+right[2]
            if Q.max()<0:
                upper=-np.log(-np.expm1(Q)).sum()-a*right[2]-(np.array(lam)+[2,1,0])@right[1]
                assert upper>=left[3]-1e-8
            print('%2d   %2d %17s      %8.5f   %8.5f  %8.4f'%
                  (a,h,str(lam),S*exp(-left[0]),T*exp(-right[0]),T/S))


if __name__=='__main__':
    run()

