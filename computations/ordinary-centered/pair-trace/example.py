"""Actual nonzero states entering one output, at a small scale outside (4)."""
from itertools import permutations
from functools import cache
from traces import extend, theta, content
from mixed import coefficient


@cache
def size(degrees):
    return extend((0,0,0),tuple(sorted(degrees)))[mu]


def pair_counts(x,y,rest):
    vals=[]
    for s in range(min(x,y)+1):
        vals.append(extend((x+y-s,s,0),rest)[mu])
    return vals


def path():
    # At low degree q the full kernel L_{q,c} is V_q. All factors in
    # the high multiset below are distinct, independently of the donor.
    assert sum(mu)+mu[0]<=a*c and sum(beta)+i-len(beta)==sum(mu)
    start=size((i,i,8))
    middle=size((i,8,12,8))
    goal=size(beta+(16,))
    u=pair_counts(8,12,(i,8))
    v=pair_counts(6,7,(8,11,16))
    assert 0<start==u[0]<=sum(u)==middle<=v[0]+v[1]<=sum(v)==goal
    print("weights on one path",start,middle,goal,"restricted pair dimensions",u[0],sum(v[:2]))
    return goal


def incoming(t,goal):
    trace=0
    used=0
    checked=0
    supports=set()
    for x,y in permutations(beta,2):
        rest=tuple(v for v in beta if v not in (x,y))
        vals=pair_counts(x,y,rest+(16,))
        energy=sum(theta(x,y,s)*n for s,n in enumerate(vals))
        assert sum(vals)==goal
        trace+=energy
        if max(x,y)>t:
            continue
        alpha=tuple(v+(v>t) for v in rest)
        L=sum(v>t for v in rest)
        j=x+y-L-1
        q=j-1-len(alpha)
        if q<2 or j>=i:
            continue
        assert q<a and j+max(a+1,*alpha)<=a+i
        assert i-j-1+q==16 and sum(alpha)+q+i==sum(mu)
        assert max(alpha)<=a+1 and t+1 not in alpha
        old=size((i,q)+alpha)
        assert old<=sum(vals[:L+1])
        assert theta(x,y,L)*old<=energy
        if old:
            supports.add(j)
            checked+=1
            used+=theta(x,y,L)*old
    # Aggregate scalar over every type before adjoining the linear V_16.
    by=extend((0,0,0),beta)
    independent=sum(n*(content(rho)-content(beta[::-1]))
                    for rho,n in by.items()
                    if all(v>=w>=u for v,w,u in zip(mu,rho,mu[1:]+(0,))))
    assert trace==independent and used<=trace
    assert len(supports)>1
    print("cut",t,"ordered inputs",checked,"supports",sorted(supports),
          "weighted use",used,"total trace",trace)


if __name__=="__main__":
    a,i,c=18,20,4
    mu=(20,20,8)
    beta=(6,7,8,11)
    goal=path()
    for t in (8,9,10,11,18):
        incoming(t,goal)
    for k in range(3,41):
        base=coefficient(k,k,(k+1,))
        K=coefficient(k+1,k,(k+1,))-base
        C=coefficient(k,k+1,(k+1,))-base
        assert K==C==1
    print("binary equality K=C=1 from a=3 through 40")
