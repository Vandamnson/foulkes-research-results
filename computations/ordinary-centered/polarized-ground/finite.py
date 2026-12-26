"""Gap two. Ground coefficients by multiplication, other modes by signed factors."""
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'mixed-center'))
from mixed import mixed, perms, direct
from cycle import alpha
from packed import coefficient
assert __debug__


def ground(cap):
    out=[Counter() for i in range(cap+1)]
    out[0][0,0]=1
    for i,j,k in alpha(3,3):
        for n in range(1,cap+1):
            for (x,y),val in out[n-1].items():
                if x+i<=cap+3 and y+j<=cap+3:
                    out[n][x+i,y+j]+=val
    return out


def rest():
    # Three negative letters in a single alphabet of dimension one.
    # Exterior corrections have site degree zero.
    dp=Counter({(0,0,0,0):1})
    for i,j,k in alpha(1,3):
        old=dp.copy()
        for (l,t,x,y),v in old.items():
            dp[l,t+1,x+i,y+j]-=v
    for r in range(1,4):
        for i,j,k in alpha(3+r,3):
            for (l,t,x,y),v in dp.copy().items():
                for a in range(1,(3-t)//r+1):
                    dp[l+a,t+a*r,x+a*i,y+a*j]+=v
    return {(l,x,y):v for (l,t,x,y),v in dp.items() if t==3 and v}


def target(b,free,Q):
    return sum(sign*v*Q[b-k][b+1+shift[0]-i,b+1+shift[1]-j]
               for shift,sign in perms(3)
               for (k,i,j),v in free.items() if k<=b)


if __name__=='__main__':
    free=rest()
    Q=ground(59)
    for b in (5,7,9,11):
        value=target(b,free,Q)
        assert value==mixed(b,3,1,(b+1,)*3,(3,))
        if b==5:
            shape=(9,6)
            assert value==direct(b,b-2,shape)
            assert direct(b-2,b,shape)==1
    print("4 checks against the mixed recursion, 1 also by direct plethysm")
    for n in range(4,60,2):
        g=sum(p*Q[n][n+a[0],n+a[1]] for a,p in perms(3))
        assert g==coefficient(n,3)>=1+max(0,(n-4)//12)
    print("28 ground counts compared with packed weights and the independent products")
    for b in (23,35,47,59):
        c=b+1
        S=mixed(b-2,1,1,(c,),(3,))
        T=target(b,free,Q)
        A=coefficient(c-20,3)
        print("a b",b-2,b,"S T rectangular lower bound",S,T,A)
        assert S==1 and T>=A>=1+(c-24)//12
