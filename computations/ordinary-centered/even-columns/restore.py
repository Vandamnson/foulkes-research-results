"""Skew-tableau cost and the unmarked product for the remaining diagram."""
from collections import Counter
from functools import cache
from math import comb
from sectors import parts,chi
from filling import fill,transpose,mult
assert __debug__


@cache
def paths(phi,theta):
    if len(phi)<len(theta) or any(x<y for x,y in zip(phi,theta)):
        return 0
    if phi==theta:
        return 1
    return sum(paths(phi[:i]+((x-1,) if x>1 else ())+phi[i+1:],theta)
               for i,x in enumerate(phi) if i+1==len(phi) or x>phi[i+1])


def check(phi,theta,cut,seen):
    f=paths(phi,theta)
    if not f:
        return
    s=theta[0]
    r=sum(x>cut for x in phi)
    pi=phi[r:]
    w=max(s,sum(x>cut for x in transpose(pi)))
    rho=tuple(min(x,w) for x in pi)
    gamma=tuple(x-w for x in pi if x>w)
    assert max((len(gamma),)+gamma)<=cut
    u=sum(gamma)
    t=sum(phi)-sum(theta)
    g=chi(gamma,(1,)*u)
    assert f<=comb(t,u)*(r+w)**(t-u)*g
    seen["skew path bounds"]+=1
    if not rho or sum(rho)<4 or rho[0]<2:
        return
    b=list(transpose(rho))
    odd=sum(b)%2
    if odd:
        b[-1]-=1
        b=[x for x in b if x]
    if len(b)<2:
        return
    b[-1]-=1;b[-2]-=1
    b=tuple(x for x in b if x)
    if 2*b[0]>sum(b):
        return
    code=fill(b)
    blocks=tuple(sorted((len(a),n) for a,n in code.items()))
    amp=mult(transpose(b),blocks)
    assert amp>=1
    extra=tuple((j,1) for j in phi[:r])+((2,1),)+((1,1),)*(u+odd)
    actual=mult(phi,tuple(sorted(extra+blocks)))
    assert actual>=g*amp
    seen["restored products"]+=1
    seen["restored with a residual diagram"]+=bool(u)
    seen["odd left part"]+=odd
    seen["extra top row and residual diagram"]+=bool(r*u)


if __name__=="__main__":
    seen=Counter()
    for n in range(5,15):
        for phi in parts(n):
            if len(phi)>6:
                continue
            for t in range(1,min(n-1,6)):
                for theta in parts(n-t,4):
                    for cut in (2,3,4,6):
                        check(phi,theta,cut,seen)
    for key,v in sorted(seen.items()):
        print(key,v)
    assert seen["extra top row and residual diagram"]
