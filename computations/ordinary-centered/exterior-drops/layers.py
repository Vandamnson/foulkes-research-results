"""Tests on each common-root summand for h<=22."""
import sys
sys.path.insert(0,"../common-roots")
from odd import diff,hw
from cluster import G
assert __debug__


def test(u,d,i):
    v=diff(u,u+d,i)
    assert min(v)>=0
    if min(hw(v).values(),default=0)>=0:return ()
    top=len(v)-1
    def value(t,w):
        if (top+t-w)%2:return 0
        j=(top+t-w)//2
        if j<0 or j>top:return 0
        return v[j]-(v[j-t-1] if j>=t+1 else 0)
    def negative(t):
        return {top+t-2*j:-m for j in range(t+1,min(top,(top+t)//2)+1)
                if (m:=v[j]-v[j-t-1])<0}
    bad=[]
    if i==1:
        for t in range(u,top):
            for w,k in negative(t).items():
                if w or value(t,2)<k:bad.append((t,w))
                elif d!=1:bad.append((t,w))
        return bad
    neg={t:negative(t) for t in range(0,top)}
    for s in range(top+i+1):
        needed={w:0 for w in neg.get(s+i,{})}
        for j in range(1,min(i,s)+1):
            t=s+i-2*j
            for w,a in neg.get(t,{}).items():
                needed[w]=needed.get(w,0)+a
        for w,k in needed.items():
            if value(s+i,w)<k:bad.append((s,w))
    return bad
if __name__=="__main__":
    for n,k,r in [(4,2,0),(4,3,0),(5,4,0),(5,40,2),(5,42,2)]:
        mult=hw(G(n,k)).get(r,0)
        assert mult>=1
        print("G",n,k,"multiplicity",r,mult)
    for h in range(23,65):
        assert hw(G(4,2*h-5)).get(2,0)==0
    bad=[]
    checks=0
    for N in range(4,46,2):
        for u in range(1,N//2):
            d=N-1-2*u
            for i in range(1,u):
                errors=test(u,d,i)
                if errors:bad.append((u,d,i,errors[:8]))
                assert (not errors if i==1 or d>1 else all(w==0 for t,w in errors))
                checks+=1
    print('tests',checks)
    print('triples with a remaining scalar obstruction at i>1',[(u,d,i) for u,d,i,_ in bad])
