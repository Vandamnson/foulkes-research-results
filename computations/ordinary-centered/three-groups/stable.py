"""Positive stable source labels and finite target witnesses for one to three exact rows."""
from finite import cache,coefficient,down,parts


@cache
def limit(sig,theta):
    v=sum(theta)
    if not v:return int(not sig)
    if len(sig)>v or (sig and sig[0]>2):return 0
    total=0
    for j in range(1,v+1):
        for t in range(1,v//j+1):
            T=down(theta,j,t)
            if not T:continue
            for s in ((2,) if t==1 else (0,1,2)):
                for a,x in down(sig,j,s):
                    for b,y in T:
                        total+=t*x*y*limit(a,b)
    assert total>=0 and total%v==0
    return total//v


def tasks():
    for t in range(1,4):
        for d in range(2):
            for p in range(t+3-d):
                sig=(2,)*t+(1,)*p
                v=2+2*t+p-d
                for theta in parts(v,v,v):
                    A=limit(sig,theta)
                    start=max(t+p+len(theta)+2,11)
                    b=start+(start%2==0)
                    if A:yield b,t,p,d,theta,A


if __name__=='__main__':
    print('t p delta theta b A T')
    data=sorted(tasks())
    assert len(data)==375
    for b,t,p,d,theta,A in data:
        R=b-2-t-p
        assert R>=len(theta)
        x=tuple(i+1 for i in theta)+(1,)*(R-len(theta))
        y=(b,b-d)+(1,)*t
        T=coefficient(b,x,y,1)
        assert 0<A<T
        print(t,p,d,','.join(map(str,theta)),b,A,T)
