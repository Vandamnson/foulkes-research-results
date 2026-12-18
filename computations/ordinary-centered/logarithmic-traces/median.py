"""Exact tests for the median comparison and the conditional count estimate."""
from fractions import Fraction as Q
from pathlib import Path
import sys
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'balanced-flags'))
from check import branch,pts,info,dim
from survival import violations
assert __debug__


def edges(x):
    s=len(x)
    m=(s-1)//2
    c=x[m]
    med=x[:m]+x[m+1:]
    missing=sum((s-i-1)*(h-u) for i,(h,u) in enumerate(zip(x,x[1:]+(0,))) if i>=m)
    assert missing==sum(max(0,c-h) for h in x)
    z,L,R,v=info(x)
    for y in branch(x):
        zp,Lp,Rp,vp=info(y)
        assert R>=Rp
        e=[a-b for a,b in zip(med,y)]
        up=sum(max(0,i) for i in e)
        down=sum(max(0,-i) for i in e)
        upper=(s*s-1)*v-s*(s-2)*vp+s*(z-c)**2-(s-1)*(zp-c)**2
        loss=sum((a-c)**2 for a in x)-sum((u-c)**2 for u in y)
        assert (up+down)**2<=2*(up**2+down**2)<=2*loss<=2*upper
        assert up+down==sum(abs(sum(a>=h for a in med)-sum(a>=h for a in y))
                            for h in range(1,x[0]+1))
        yield int(loss==up**2+down**2 and loss>0)


def counts(x,a):
    s=len(x)
    v=violations(x,a)
    D=dim(x)
    assert sum(v)==D and v[-1]==0
    first=sum(i*k for i,k in enumerate(v))
    if not first:
        return 0
    second=sum(i*(i-1)*k for i,k in enumerate(v))
    p=Q(first,s*D)
    p2=Q(second,s*(s-1)*D)
    # The actual first deletion law determines both W and W | high.
    whole=[0]*s
    high=[0]*s
    for y in branch(x):
        marked=sum(x)-sum(y)>a
        for i,k in enumerate(violations(y,a)):
            whole[i]+=k
            if marked:
                high[i]+=k
    assert sum(high)*s==first and sum(whole)==D
    for i in range(s):
        assert sum(high[i:])*D<=sum(whole[i:])*sum(high)
    m=s*p
    delta=(s-1)*(p-p2/p)+p
    # Exact coefficient check on (P'(u)-mP(u))/(1-u) in the power basis.
    diff=[Q((i+1)*v[i+1],D)-m*Q(v[i],D) for i in range(s)]
    assert sum(diff)==0
    assert all(sum(diff[:j])>=0 for j in range(1,s+1))
    assert sum(sum(diff[:j]) for j in range(1,s+1))==m*delta
    return 1


if __name__=='__main__':
    comparisons=sharp=events=laws=0
    for s in range(3,8):
        for N in range(1,16):
            for x in pts(N,N,s):
                for eq in edges(x):
                    comparisons+=1
                    sharp+=eq
                for a in range((N+s-1)//s,x[0]+1):
                    laws+=1
                    events+=counts(x,a)
    print('Median deletions:',comparisons,'edges,',sharp,'positive sharp interval bounds')
    print('Violation counts:',laws,'laws,',events,'nontrivial conditional comparisons')

