"""Independent character checks. First differences obtained by Weyl extraction."""
import sys
sys.path.insert(0, "../minimum-sites")
from branch import partitions, coefficient, pleth, Counter


def check(n,c,r):
    S=pleth(n,c,r)
    T=pleth(n,c+1,r)
    V=pleth(c,n,r)
    W=pleth(c+1,n,r)
    total=Counter()
    for lam in partitions(n*c,r):
        A,B,*nu=lam
        m=A-B
        for label,old,new in (('S',S,T),('T',V,W)):
            p=coefficient(old,lam)
            assert p>=0
            if not p:
                continue
            total['positive']+=1
            def shifted(q):
                return (A+n-q,B+q,*nu)
            def down(t,L=lam):
                if L[0]-n<L[1]:
                    return 0
                return coefficient(t,(L[0]-n,*L[1:]))
            prev=pleth(n,c-1,r) if label=='S' else pleth(c-1,n,r)
            v=coefficient(new,shifted(1))
            loss=0
            if m%n==0:
                d=c-m//n
                Z=pleth(n,d,r) if label=='S' else pleth(d,n,r)
                loss=coefficient(Z,(B,B,*nu))
            assert v>=p-loss
            total['order 1 losses observed']+=int(p>v)
            if m:
                assert v-down(old,shifted(1))>=p-down(prev)>=0
                total['primitive']+=1
            for k in range(2,min(m,n//2)+1):
                if ((k==2 and n>=5) or (k==4 and n>=9)
                        or m%n>=2*k-1 or m<=n-k):
                    q=coefficient(new,shifted(k))
                    assert q>=p, (label,n,c,lam,p,k,q)
                    total['order '+str(k)]+=1
    return total


if __name__=='__main__':
    total=Counter()
    for n,c,r in [(3,4,3),(4,4,4),(5,3,5),(5,5,4),(5,6,4),(6,5,4),
                  (6,7,3),(7,8,3),(8,8,3),(9,4,4),(9,9,3),(10,6,3),
                  (11,7,3),(12,8,3)]:
        data=check(n,c,r)
        print(n,c,r,dict(data),flush=True)
        total+=data
        pleth.cache_clear()
    print('total',dict(total))
    assert coefficient(pleth(4,3,2),(9,3))==1
    assert coefficient(pleth(4,4,2),(11,5))==0
    print('verified the four-site exception')
