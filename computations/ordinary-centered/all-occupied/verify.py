"""Supplementary comparison of the two groupings, with unrelated parameter sizes."""
from direct import *
from ranges import certificate

def difference(f,g):
    if len(f)>=len(g):return diff(f,g)
    return [-x for x in diff(g,f)]

def verify(r,B,v,x,y,counts):
    M=v+1
    D=x+y
    s=v+B
    K=r*(B-1)-2*v
    assert K<=r-2 and r<=v and B>=r+2 and (s+D>=54 or D>=13)
    by_h={}
    for h in range(1,r+1):
        t=h*B-2*v-r
        if h==r:t=max(0,t)
        for i in range(1,min(h,y)+1):
            Z=diff(G(x+i,y-i),G(y+i,x-i))
            a=mul(G(i,M-i),G(h-i,M-h))
            b=mul(G(s-i,D+h),Z)
            by_h[h,i]=mul((1,)*abs(t),mul(a,b))
    result=()
    for h in range(r-1,1,-2):
        for i in range(1,min(h,y)+1):
            part=by_h.pop((h,i))
            if h>i:
                k=2*v+r-h*B
                d=h-i
                kind='large' if k>=B+2*d-2 else certificate(r,B,h,i,d,k,M-i,s-i)[0]
                counts[kind]+=1
                if kind in ('two steps','residual'):
                    assert h==r-1
                    part=add(part,by_h.pop((r,i)))
                part=difference(part,by_h.pop((h-1,i)))
            test(part)
            result=add(result,part)
    for (h,i),part in by_h.items():
        assert h==r or (h==1 and r%2==0)
        if part:test(part)
        result=add(result,part)
    p,q=orientation(r,B,v,x)
    u,w=orientation(r,B,v,y)
    ax=G(s+x,y)
    by=G(s+y,x)
    left=add(mul(ax,p),mul(by,w))
    right=add(mul(ax,q),mul(by,u))
    assert not any(difference(result,difference(left,right)))
    G.cache_clear()

if __name__=="__main__":
    counts=Counter()
    examples=((4,6,9,6,7),(4,8,17,4,9),(5,8,18,2,11),
              (5,15,44,1,2),(6,9,23,3,10),(6,9,42,1,2),
              (7,10,29,6,7),(8,10,33,2,11),(8,11,50,3,4),
              (9,12,46,3,4),(10,12,51,3,4),(10,12,57,2,5),
              (11,13,62,2,3),(12,14,73,4,5),(12,14,79,1,4))
    for args in examples:verify(*args,counts)
    print("two groupings agree",len(examples))
    print("paired terms by method",sorted(counts.items()))
    assert len(counts)==4
