"""Recompute the stable source counts on actual labels in the stable range."""
from stable import limit
from finite import parts,coefficient


def verify(t):
    tests=pos=0
    for d in range(2):
        for p in range(t+3-d):
            sig=(2,)*t+(1,)*p
            v=2+2*t+p-d
            for theta in parts(v,v,v):
                A=limit(sig,theta)
                b=max(sum(sig)+v+1,2+t+p+len(theta))
                b+=int(not b%2)
                R=b-2-t-p
                alpha=tuple(x+1 for x in theta)+(1,)*(R-len(theta))
                s=coefficient(b-1,alpha,(b-d,)+(1,)*t,0)
                assert s==A,(t,d,p,theta,s,A)
                tests+=1
                pos+=A>0
    print('t',t,'limits checked',tests,'positive',pos)


if __name__=='__main__':
    for t in (1,2,3):verify(t)
