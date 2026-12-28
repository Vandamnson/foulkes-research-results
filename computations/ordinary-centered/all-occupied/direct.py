"""Small total indices, directly at the two ordinary orientations."""
import sys
from collections import Counter
sys.path.insert(0,"../odd-exterior")
from gaussian import G,mul,diff,test

def add(f,g):
    if not g:return f
    if len(f)<len(g):return add(g,f)
    r=(len(f)-len(g))//2
    assert 2*r==len(f)-len(g)
    a=list(f)
    for j,v in enumerate(g):a[r+j]+=v
    return a

def orientation(r,B,v,x):
    s=v+B
    M=v+1
    pos=neg=()
    for h in range(r+1):
        t=h*B-2*v-r
        if h==r:t=max(t,0)
        if not t:continue
        part=mul(mul(G(h,M-h),(1,)*abs(t)),G(s,x+h))
        if (-1)**(r-h)*t>0:pos=add(pos,part)
        else:neg=add(neg,part)
    return pos,neg

def direct(r,B,v,x,y):
    s=v+B
    p,q=orientation(r,B,v,x)
    u,w=orientation(r,B,v,y)
    ax=G(s+x,y)
    by=G(s+y,x)
    pos=add(mul(ax,p),mul(by,w))
    neg=add(mul(ax,q),mul(by,u))
    test(diff(pos,neg))

if __name__=="__main__":
    counts=Counter()
    for r in range(4,54):
        for B in range(r+2,54):
            for v in range(r,54-B):
                if r*(B-1)-2*v>=r-1:continue
                for D in range(3,12,2):
                    if v+B+D>=54:continue
                    for x in range(1,D//2+1):
                        direct(r,B,v,x,D-x)
                        counts[r]+=1
    print("by rho",sorted(counts.items()))
    print("full relation comparisons",sum(counts.values()))
