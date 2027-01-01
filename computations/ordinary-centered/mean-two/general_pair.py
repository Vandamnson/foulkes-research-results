"""Checks for the two comparisons at the unrestricted tail and the small total indices."""
import sys
from collections import Counter
from pathlib import Path

assert __debug__
sys.dont_write_bytecode=True
root=Path(sys.argv[1] if len(sys.argv)>1 else "..")
sys.path.insert(0,str(root/"odd-exterior"))
sys.path.insert(0,str(root/"all-occupied"))
from gaussian import G,mul,diff,test
from ranges import certificate

def check_certificates():
    counts=Counter()
    for r in (4,5):
        for B in range(r+2,11):
            for delta in range(B-r-1):
                for h in range(r-1,1,-2):
                    for i in range(1,h):
                        d=h-i
                        for k in range((r-h)*B-r+2,B+2*d-2):
                            R=h*B+k-r
                            n=R+delta+r+2-B-i
                            S=n+B-1
                            args=(r,B,h,i,d,k,n,S)
                            kind,u,q=certificate(*args)
                            assert kind in ("one step","two steps"),(args,delta)
                            counts[r,kind]+=1
    print("finite certificates",sorted(counts.items()),flush=True)

def add(f,g):
    if not g:return f
    if len(f)<len(g):return add(g,f)
    r=(len(f)-len(g))//2
    assert 2*r==len(f)-len(g)
    a=list(f)
    for j,v in enumerate(g):a[r+j]+=v
    return a

def orientation(r,M,B,R,x):
    s=M+B-1
    pos=neg=()
    for h in range(1,r+1):
        t=h*B-R-r
        if h==r:t=max(t,0)
        if not t:continue
        part=mul(mul(G(h,M-h),(1,)*abs(t)),G(s,x+h))
        if (-1)**(r-h)*t>0:pos=add(pos,part)
        else:neg=add(neg,part)
    return pos,neg


def direct(r,M,B,R,x,y):
    s=M+B-1
    p,q=orientation(r,M,B,R,x)
    u,w=orientation(r,M,B,R,y)
    ax=G(s+x,y)
    by=G(s+y,x)
    pos=add(mul(ax,p),mul(by,w))
    neg=add(mul(ax,q),mul(by,u))
    test(diff(pos,neg))

def check_direct():
    counts=Counter()
    for r in range(3,54):
        for B in range(r+2,54):
            for delta in range(B-r-1):
                for R in range(r*(B-2)+2,54):
                    s=R+delta+r+1
                    M=s+1-B
                    if M<=r:continue
                    for D in range(3,12,2):
                        if s+D>=54:continue
                        for x in range(1,D//2+1):
                            direct(r,M,B,R,x,D-x)
                            counts[r]+=1
    print("small two-orientation checks",sorted(counts.items()))
    print("comparisons",sum(counts.values()))

if __name__=="__main__":
    check_certificates()
    check_direct()


def adjacent_supplement():
    from ast import literal_eval
    pairs=literal_eval((root/"adjacent-twists"/"spectrum.txt").read_text().splitlines()[2])
    assert len(pairs)==40
    total=0
    for A,B in pairs:
        for n,P in sorted({(A,B),(B,A)}):
            if n<6 or P<7 or P%2==0:continue
            x=(P-3)//2
            for M in range(3,n):
                for i in (1,2):
                    j=x+1-i
                    Z=diff(G(j,2*x+1-j),G(j-1,2*x+2-j))
                    test(mul(mul(G(n,P),Z),G(i,M-i)))
                    total+=1
    print("adjacent products at second site",total)

if __name__=="__main__":
    adjacent_supplement()
