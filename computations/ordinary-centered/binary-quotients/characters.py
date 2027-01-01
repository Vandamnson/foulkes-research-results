"""Test the first differences by ordinary Schur multiplicity extraction."""
import sys
sys.path.insert(0,'../minimum-sites')
from branch import pleth, coefficient, partitions, Counter


def check(n,b,r):
    counts=Counter()
    for outer in (False,True):
        def p(c,lam):
            if c<0 or any(x<0 for x in lam) or sorted(lam,reverse=True)!=list(lam):
                return 0
            return coefficient(pleth(c,n,r) if outer else pleth(n,c,r),lam)
        for lam in partitions(n*b,r):
            A,B,*nu=lam
            m=A-B
            if m<1 or m>=n:continue
            d=p(b,lam)
            if not d:continue
            for k in range(1,min(n//2,m)+1):
                if k%2 and n<3*k-2:continue
                if not k%2 and (k>4 or n<2*k+1 or k==4 and m==n-1):continue
                t=p(b+1,(A+n-k,B+k,*nu))-p(b,(A-k,B+k,*nu))
                if k==2 and n in (5,7) and m==n-1:
                    D=(n-1)**2//2
                    loss=p(b-n+1,(B-D,B-D,*nu))
                    assert t>=d-loss
                    counts['drops']+=int(t<d)
                    counts['allowance']+=1
                else:
                    assert t>=d,(n,b,outer,lam,k,d,t)
                    counts[k]+=1
    return counts


if __name__=='__main__':
    total=Counter()
    for n,b,r in [(5,4,4),(5,5,4),(5,6,4),(6,5,4),(6,6,4),(7,6,3),
                  (7,7,3),(8,7,3),(9,8,3),(10,3,4),(10,5,3),(11,6,3),
                  (13,5,3),(15,5,3)]:
        stats=check(n,b,r)
        print(n,b,r,dict(stats),flush=True)
        total+=stats
        pleth.cache_clear()
    print('total',dict(total))
