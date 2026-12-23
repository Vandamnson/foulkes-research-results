"""Check sharp arithmetic at both parity thresholds, using the largest possible blocks."""
from math import comb
assert __debug__


def check(a,p,m):
    t=p-m+1  # largest block
    d=a-t
    assert a>2*p and d>=m
    if a%2==0:
        e=m+2
        assert 3<=e<=a+1
        assert d>=m+e-1
        return
    if m==1:
        return
    h=m-1
    e=2*((h+3)//2)
    assert h<=(a-1)//2 and h+2<=e<=m+2
    assert e<=a+1 and d>=m+e-2
    for i in (1,2):
        if i<=h-1:
            k=(h-1-i)//2+1
            assert i+2*k>h-1 and i+k<=e//2
    two=p-m+2
    assert a+m-2<2*a-two
    assert a-two>h
    for n in (2,m):
        if n>m: continue
        k=n-1
        assert a-two>=n
        if k>=2:
            three=p-m+3
            # In all but the first undo, the starting degree is smaller by >=1.
            assert a-three>=2*k
            assert a-two>=k+1


def example(p):
    a=2*p+1
    V={(a-i,i,0) for i in range(p+1)}|{(a-1-i,i,1) for i in range(p)}
    assert len(V)==a and tuple(map(sum,zip(*V)))==(a*a-p*p-p,p*p,p)
    for M in V:
        for i,j in ((0,1),(0,2),(1,2)):
            if M[j]:
                v=list(M)
                v[j]-=1
                v[i]+=1
                assert tuple(v) in V
    lam=(a*a-p*p-p+1,p*p+1,p+1)+(1,)*(a-3)
    assert sum(lam)==a*(a+1)
    return lam[:3]


def outside(q):
    p=comb(q+2,3)
    m=comb(q+1,2)
    for a in (2*p+1,2*p+2):
        b=comb(a-m,2)+comb(q+1,3)
        assert a-m>q and 4*m<a and 4*(b+1)>a*a+4*a
        assert a*a-b-p>=b>=p
        assert a-1+p+b>=a*a//4+2*a-2
        assert a<14*p-30 and a<6*p-5
        if q<=12:
            V={(a-i,i,0) for i in range(a-m)}
            V|={(a-i-j,i,j) for i in range(q) for j in range(1,q-i+1)}
            assert len(V)==a and tuple(map(sum,zip(*V)))==(a*a-b-p,b,p)
            for M in V:
                for i,j in ((0,1),(0,2),(1,2)):
                    if M[j]:
                        v=list(M)
                        v[j]-=1
                        v[i]+=1
                        assert tuple(v) in V
            assert all(b+1>k*(a+2-k)-1 for k in range(1,a))
        if q in (4,5,12):
            print('outside earlier tests q',q,'a',a,'p',p,'top rows',(a*a-b-p+1,b+1,p+1))


if __name__=='__main__':
    count=0
    for p in range(1,501):
        for m in range(1,p+1):
            for a in (2*p+1,2*p+2):
                check(a,p,m)
                count+=1
        if p in (2,3,4,5,10,20,50,100,500):
            print('p',p,'first odd a',2*p+1,'first even a',2*p+2,'top rows',example(p))
    print('boundary parameter triples',count)
    for q in range(4,501):
        outside(q)
