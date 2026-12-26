"""Recompute the positive target witnesses at width a, in symmetric site degree zero."""
from finite import cache,parts,skew,down
from pathlib import Path


@cache
def free(n,x,y):
    if len(x)>n or len(y)>n:return 0
    assert sum(x)==sum(y)
    if not n:return int(not x)
    if not x or n==1:return 1
    s=0
    for j in range(1,n+1):
        for d in range(sum(x)//j+1):
            for u,p in down(x,j,d):
                if len(u)>n-j:continue
                for v,r in down(y,j,d):
                    if len(v)<=n-j:
                        s+=p*r*free(n-j,u,v)
    assert s>=0 and s%n==0
    return s//n


def target(n,x,y):
    total=0
    for k in range(sum(x)+1):
        for h in parts(k,2,len(x)):
            left=skew(x,h,True)
            if not left:continue
            right=skew(y,h,False)
            for u,p in left:
                for v,r in right:total+=(-1)**k*p*r*free(n,u,v)
    return total


def verify(b):
    rows=Path(__file__).with_name('stable.txt').read_text().splitlines()[1:]
    count=0
    for line in rows:
        t,p,d,theta,w,A,T=line.split()
        if int(w)!=b:continue
        a=b-1
        R=b-2-int(t)-int(p)
        v=tuple(map(int,theta.split(',')))
        x=tuple(z+2 for z in v)+(2,)*(R-len(v))+(1,)*int(p)
        val=target(b,x,(a,a-int(d)))
        assert val==int(T) and val>int(A),(line,val)
        count+=1
    print('b',b,'symmetric targets checked',count)


if __name__=='__main__':
    for b in (11,13,15,17):verify(b)
