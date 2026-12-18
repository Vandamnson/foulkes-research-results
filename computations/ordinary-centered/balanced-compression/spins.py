"""Spin probabilities computed by two-coordinate restriction and by weight paths."""
from fractions import Fraction as Q
from collections import Counter
from functools import cache
from polynomial import pts,ordered,smaller,info,branch
assert __debug__


@cache
def spins(x,d):
    n=len(x)
    if n==2:
        return Counter({x[0]-d:1})
    ans=Counter()
    for y in smaller(x,d):
        ans.update(spins(y,d))
    return ans


@cache
def weight(x,content):
    if len(x)==1:
        return int(x==content)
    return sum(weight(y,content[:-1]) for y in branch(x)
               if sum(x)-sum(y)==content[-1])


if __name__=='__main__':
    labels=tests=0
    for n in range(3,8):
        for d in range(1,min(6,22//n+1)):
            for x in pts(n*d,n*d,n):
                if x[-1]: continue
                J=spins(x,d)
                Z=ordered(x,d)
                assert sum(J.values())==Z
                assert sum(j*(j+1)*v for j,v in J.items())==Z*info(x)[3]*Q(n+1,n)
                ks=[]
                for h in range(d+1):
                    k=weight(x,(d,)*(n-2)+(d-h,d+h))
                    assert k==sum(v for j,v in J.items() if j>=h)
                    ks.append(k)
                    tests+=1
                assert all(p*p>=q*s for q,p,s in zip(ks,ks[1:],ks[2:]))
                labels+=1
    print('Two-coordinate strings and root multiplicities:',labels,'labels,',tests,'shifts')

