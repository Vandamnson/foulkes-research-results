"""Checks of binary rank, the order-four identity, and the primitive examples."""
import sys
sys.path.insert(0,"../centered-raising")
from rank import column,P
from collections import Counter
from itertools import combinations_with_replacement
from math import comb,factorial

def rank(qs):
    piv={}
    for v in qs:
        while v:
            z=min(v)
            if z not in piv:
                w=pow(v[z],-1,P)
                piv[z]={i:x*w%P for i,x in v.items()}
                break
            w=v[z]
            for i,x in piv[z].items():
                c=(v.get(i,0)-w*x)%P
                if c:v[i]=c
                else:v.pop(i,None)
    return len(piv)
def test(n,m,k,H):
    qs=[column(n,m,k,j,H) for j in range(m+1)]
    for i in range(m-2*k+1):
        qs.append({j+i:x%P for j,x in H.items() if x%P})
    return len(qs)-rank(qs)


def tv2(p,q,k):
    m,u=p
    n,v=q
    x=Counter()
    for i,a in u.items():
        for j,b in v.items():
            if a*b:x[i+j-k]+=a*b*coef(m,n,i,j,k)
    return m+n-2*k,{i:r for i,r in x.items() if r}
def power(p,k):
    val=0,{0:1}
    for i in range(k):
        val=tv2(val,p,0)
    return val
def aug(n,m,k,h,u):
    qs=[column(n,m,k,j,h) for j in range(m+1)]
    for i in range(m-2*k+1):
        qs.append({j+i:x%P for j,x in h.items() if x%P})
    return rank(qs+[{i:x%P for i,x in u.items() if x%P}])

def ff(a,d):return comb(a,d)*factorial(d) if a>=d else 0
def coef(m,n,j,s,k):
    return sum((-1)**i*comb(k,i)*ff(m-j,k-i)*ff(j,i)*ff(s,k-i)*ff(n-s,i) for i in range(k+1))


def quartic():
    cases=[]
    for n in range(9,40):
        for g in [2,3]:
            m=n-g
            if m<8 or m%2:
                continue
            if coef(m,n,m//2,n//2,4)==ff(n,4)*ff(m//2,4):
                cases.append((n,m))
    assert cases==[(10,8)]
    count=0
    for a,b,c in combinations_with_replacement(range(11),3):
        left=right=0
        for j,s,r in [(a,b,c),(b,c,a),(c,a,b)]:
            left+=coef(10,10,j,s,6)*coef(8,10,j+s-6,r,4)
            right+=coef(10,10,j,s,10)
        assert left==210*right
        count+=1
    h={0:1,10:1,2:1,6:1}
    H=10,h
    U=tv2(tv2(H,H,2),H,8)
    r=aug(10,8,4,h,U[1])
    assert r==10
    print('order four',cases,'identities',count,'augmented rank',r)


def variation():
    for n in range(9,40,2):
        m=n-1
        r=m//2
        h={0:1,n:1,2:1,n-4:1}
        H=n,h
        Q=tv2(H,H,n-1)
        B=tv2(H,H,n-3)
        U=tv2(power(Q,r-2),tv2(H,tv2(Q,B,1),3),0)
        dim=aug(n,m,2,h,U[1])
        assert dim==2*n-4
        assert test(n,m,2,h)==1
        print('variation n',n,'augmented rank',dim)
        if n>=13:
            assert Q[1]=={1:2*ff(n,n-1)**2}
            v=2*ff(n,n-3)**2
            assert B[1]=={3:v,5:6*v//(n*(n-1)),
                          1:72*(n-6)*v//(n**2*(n-1)**2*(n-2))}
            assert coef(n,6,n-4,5,3)==-720*(n-6)
            assert coef(n,6,n,1,3)==-60*ff(n,3)
            assert coef(n,6,2,5,3)==60*(n-6)*(n-3)*(n-2)
            assert coef(n,6,2,1,3)==120*(n-2)


def rectangles(n,b,i):
    a=[1]+[0]*i
    for j in range(1,b+1):
        for t in range(i,j+n-1,-1):
            a[t]-=a[t-n-j]
        for t in range(j,i+1):
            a[t]+=a[t-j]
    return a[i]-a[i-1]


def drops():
    for n,p,q in [(5,2,1),(7,7,6)]:
        b=n-1
        B=b*b//2
        assert rectangles(n,b,B)==p
        assert rectangles(n,b+1,B+2)-rectangles(n,b,B+2)==q
        print('n',n,'b',b,'B',B,'primitive drop',p,q)


def small():
    stats=Counter()
    for n in range(5,23):
        for k in range(1,1+n//2):
            if k%2==1 and n<3*k-2:
                continue
            if k%2==0 and (k>4 or n<2*k+1):
                continue
            for m in range(k,n):
                if k==4 and m==n-1:
                    continue
                if (n,m,k)==(10,8,4):
                    continue
                expected=int(k==2 and n%2==1 and m==n-1)
                assert min(test(n,m,k,{i:pow(i+2,p,P) for i in range(n+1)})
                           for p in (47,61))==expected,(n,m,k)
                stats[k]+=1
    print('sample quotient ranks by order',dict(stats))


if __name__=='__main__':
    quartic()
    variation()
    drops()
    small()
