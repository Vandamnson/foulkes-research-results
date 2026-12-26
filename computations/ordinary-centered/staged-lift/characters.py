"""Gap two with one Z row and one X row. Compute the target by weight DP."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"mixed-center"))
from mixed import mixed, direct, corrections, monomials
from packed import coefficient
from bounds import c0, lists, even_up
assert __debug__


@cache
def free(h,v):
    # In tuple (n,z,t,i,j) store site degree, Z, X, first two core weights.
    # The third core weight is determined. Drop pure ground modes here.
    dp=Counter({(0,0,0,0,0):1})
    for z in range(h+1):
        for t in range(v+1):
            if z+t==0 or 3+t<z: continue
            for i,j,k in monomials(3+t-z,3):
                for (N,Z,T,I,J),a in list(dp.items()):
                    r=1
                    while Z+z*r<=h and T+t*r<=v:
                        dp[N+r,Z+z*r,T+t*r,I+i*r,J+j*r]+=a
                        r+=1
    result={}
    for (n,z,t,i,j),a in dp.items():
        result.setdefault((z,t),[]).append((n,i,j,a))
    return result


def ground(cap):
    # Retain enough of both core weights to allow all Weyl shifts.
    U=[Counter() for _ in range(cap+1)]
    U[0][0,0]=1
    for i,j,k in monomials(3,3):
        for n in range(1,cap+1):
            for (x,y),a in U[n-1].items():
                if x+i<=cap+4 and y+j<=cap+4:
                    U[n][x+i,y+j]+=a
    return U


def target(U,b,h,e):
    f=free(h,h+3-e)
    total=0
    for dx,dy,sign in corrections(4,1):
        x,y,w,z=(p+i for p,i in zip((b+1,b+1,b+1-e,h),dx))
        t=h+3-e+dy[0]
        if min(x,y,w,z,t)<0: continue
        assert z<=h and t<=h+3-e
        total+=sign*sum(a*U[b-n][x-i,y-j] for n,i,j,a in f[z,t] if n<=b)
    return total


def estimate(b,h,e):
    v=h+3-e
    star=b+1-4-even_up(max(3,h))
    result=0
    rows=lists(h,v,1)
    for row in rows:
        km=sum(s>0 for t,s in row)
        vp=sum(t for t,s in row if s==0)
        L=sum(min(t,s) for t,s in row)
        N=star-c0(3,e,row)
        if N>=0 and star>0 and star-1>=km+vp+max(5,L):
            result+=coefficient(N,3) if N else 1
    return len(rows),result


if __name__=="__main__":
    U=ground(55)
    small=exact=0
    for h,e in ((1,0),(1,1),(2,0),(2,1),(2,2)):
        for b in (5,7):
            a=b-2
            c=b+1
            v=h+3-e
            s=mixed(a,1,1,(c-e,h),(v,))
            t=target(U,b,h,e)
            assert t==mixed(b,3,1,(c,c,c-e,h),(v,))
            small+=1
            if b==5:
                lam=tuple(i for i in (c+v,c-h,e) if i)
                assert sum(lam)==a*b and (s,t)==(direct(a,b,lam),direct(b,a,lam))
                exact+=1
        for b in (17,25,31,43,55):
            a=b-2
            c=b+1
            g=h-1
            s=mixed(a,1,1,(c-e,h),(h+3-e,))
            t=target(U,b,h,e)
            A,bound=estimate(b,h,e)
            assert A==s and bound<=t
            if b>=5*g+25:
                r=(b-5*g-25)//12
                assert bound>=(1+r)*s
            print("a b h e",a,b,h,e,"S T bound",s,t,bound)
    print(small,"targets compared with mixed recursion,",exact,"pairs by direct plethysm")
