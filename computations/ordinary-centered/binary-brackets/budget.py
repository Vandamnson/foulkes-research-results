"""Enumerate degree lists without requiring the two highest spaces to occur."""
from functools import cache
assert __debug__


@cache
def lists(h,v,ell,low=(1,0)):
    if v==0:
        return ((),) if h==0 and ell<=0 else ()
    rows=[]
    for t in range(low[0],v+1):
        for s in ((2,) if t==1 else range(min(h,t+1)+1)):
            if s>h or (t,s)<low or h-s<ell-int(s>0): continue
            if h-s>2*(v-t): continue
            for tail in lists(h-s,v-t,max(0,ell-int(s>0)),(t,s)):
                rows.append(((t,s),)+tail)
    return tuple(rows)


def cost(g,e,ell,h,v,L):
    k=len(L)
    n=sum(t==1 for t,s in L)
    R=sum(max(0,t-2) for t,s in L)
    x,y=k-ell,g-n
    assert min(x,y)>=0 and 2*x+R+y==2*g+2-e-ell
    D=sum(2+int(t>1 and t%2) for t,s in L)
    weights=[2*(2+int(t>1 and t%2))+t-s for t,s in L]+[1]*e
    assert sum(weights)==2*D+2
    assert D-n+g+1<=4*g+5
    if n>=2:
        assert weights[:2]==[3,3]
        weights=weights[2:]
    odd=[i for i in weights if i%2]
    even=[i for i in weights if i%2==0]
    blocks=even+[i+j for i,j in zip(odd[::2],odd[1::2])]
    assert sum(blocks)+6*(n>=2)==2*D+2
    gap=0
    for block in blocks:
        assert block<=10+2*x+2*R
        gap=abs(gap-block)
    if n>=2: gap=abs(gap-6)
    assert gap%2==0
    bound=D+gap//2+2*((g+3+x)//2)
    if bound>5*g+10:
        raise AssertionError((g,e,ell,L,bound))
    return bound


if __name__=='__main__':
    count=0
    for g in range(1,7):
        for e in (0,1):
            small=worst=0
            for ell in range(1,2*g+3-e):
                h=g+ell
                v=h+2-e
                for L in lists(h,v,ell):
                    value=cost(g,e,ell,h,v,L)
                    worst=max(worst,value)
                    count+=1
                    small+=1
            print("g e",g,e,"lists",small,"largest budget",worst,"cutoff",5*g+10)
            lists.cache_clear()
    print(count,"profiles, all within the cutoff")
