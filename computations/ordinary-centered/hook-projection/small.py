"""Even endpoints using the symmetric mixed formula at width b."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'three-groups'))
from finite import cache,skew,parts,down,direct


@cache
def raw(n,x,y):
    if len(x)>n or len(y)>n:return 0
    if not n:return int(not x and not y)
    q=(sum(y)-sum(x))//n
    assert sum(y)-sum(x)==n*q and q in (0,1)
    if n==1 or not x:return int(len(y)<=1)
    s=0
    for j in range(1,n+1):
        for d in range(sum(x)//j+1):
            left=down(x,j,d)
            if not left:continue
            right=down(y,j,d+q)
            if not right:continue
            for u,p in left:
                if len(u)>n-j:continue
                for v,r in right:
                    if len(v)<=n-j:s+=p*r*raw(n-j,u,v)
    assert s>=0 and s%n==0
    return s//n


@cache
def shifts(y,r):
    out=[]
    for k in range(sum(min(r,u) for u in y)+1):
        for h in parts(k,len(y),r):
            R=skew(y,h,False)
            if R:out.append(((-1)**k,h,R))
    return out


def coef(n,x,y):
    total=0
    for s,h,R in shifts(y,len(x)):
        if sum(h)>sum(x):continue
        for u,p in skew(x,h,True):
            for v,r in R:total+=s*p*r*raw(n,u,v)
    assert total>=0
    return total


def check(b,L):
    a=b-1
    count=pos=ties=0
    for t in range(1,L+1):
        for delta in (0,1):
            M=b+t-delta
            r=min(M//2,b-2-t)
            for u in parts(M,r,M):
                y=(b-delta,)+(1,)*t
                s=coef(a,u,y)
                z=coef(b,u,(b,)+y)
                assert z>=s,(b,t,delta,u,s,z)
                if b<=8:
                    lam=tuple(i+b for i in u)+(b,)*(b-2-t-len(u))+(a,)*t+((1,) if delta else ())
                    assert s==direct(a,b,lam,0) and z==direct(b,a,lam,0)
                count+=1
                pos+=s>0
                ties+=s==z
        print('b',b,'through t',t,'labels',count,'positive',pos,'ties',ties)


if __name__=='__main__':
    for b in range(4,18,2):check(b,b-3 if b<=10 else (4 if b==12 else 3))
