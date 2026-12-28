"""The remaining mixed tails with a single four, w=1 and f in {1,2}."""
import sys
sys.path.insert(0,"../rank-compensation")
from rank import sample, comb, good, shift, actual, tail
def screen(f,h):
    d=5-h
    p={(v,k):sample(h,-1,v+1,1,f,k) for v in range(d+1) for k in range(d+1-v)}
    for i in range(2):
        p={m:sum((-1)**(m[i]-j)*comb(m[i],j)*p[m[:i]+(j,)+m[i+1:]]
                  for j in range(m[i]+1)) for m in p}
    pts=set();rays=set()
    for j in range(50):
        if good(shift(p,1,j)):return pts,rays
        q=shift(p,1,j,True)
        q={m:y for m,y in q.items() if y}
        if q[max(q)]<0:rays.add(j+h);continue
        for i in range(500):
            if good(shift(q,0,i)):break
            if not good(shift(q,0,i,True)):pts.add((i+1,j+h))
        else:assert False
    assert False


from edge import from_profile, scalar, check_ray, direct

def relevant(v,f,k):
    s=v+f+4+k
    return 11<=s<=3*v+6+f and (v+f)%2==0

for f in (1,2):
    pts=set()
    rays=set()
    for h in range(4):
        p,r=screen(f,h)
        print("f,h",f,h,"finite",len(p),"free v at",sorted(r))
        pts|=p
        rays|=r
    for v,k in sorted(pts):
        if k in rays or not relevant(v,f,k):continue
        mu=tail(1,v,1,f)
        s=mu[0]+k+2
        if actual(mu,s)>=0:continue
        H=from_profile(1,v,1,f,k)
        test=scalar(H,s)
        assert test>=0
        print("v,f,k",v,f,k,"scalar",test)
    if rays:
        assert f==1 and rays=={0}
        for v in (1,2,3):
            assert from_profile(1,v,1,f,0)==direct(1,v,1,f,0)
        print("f=1 k=0 short checks",check_ray(1,1,f,0),"progressions",12)
