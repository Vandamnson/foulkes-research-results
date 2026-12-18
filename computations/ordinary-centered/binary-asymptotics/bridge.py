"""Finite lattice rounding and conditional concentration checks for Bridge.md."""
from collections import Counter
from fractions import Fraction as Q
from math import comb


def lattice(n,t):
    # t = a-m-2. Check every ordered pair in (4).
    pts={(u,k) for k in range(1,n+1) for u in range(t+k+1)}
    count=Counter()
    for X in pts:
        for Y in pts:
            U=tuple((3*i+j)//4 for i,j in zip(X,Y))
            V=tuple((i+3*j+3)//4 for i,j in zip(X,Y))
            assert U in pts and V in pts
            assert all(x+y==u+v for x,y,u,v in zip(X,Y,U,V))
            count[U,V]+=1
    assert max(count.values())<=4
    return len(pts)**2,max(count.values())


def mass(a,b,m,n):
    d=b-a
    assert d>n
    sums=[Q(0)]*7
    for k in range(1,n+1):
        for i in range(m-k+2,a+1):
            f=Q(m-n+1,i-1)*comb(i-1,m-k+1)*comb(i-1,n-k)*comb(i+k-2,k)
            u=a-i
            tot=0
            for l in range(min(k,u+1)):
                p=a-l
                r=b-k+1+l
                det=comb(p,i)*comb(r-1,i)-comb(p-1,i)*comb(r,i)
                assert det>0
                tot+=det
                w=f*det
                for j,x in enumerate((1,u,k,l,u*u,k*k,l*l)):
                    sums[j]+=x*w
            assert tot==comb(a,i)*comb(b-k,i)-comb(a-k,i)*comb(b,i)
    Z,*rest=sums
    assert Z.denominator==1 and Z>0
    U,K,L,U2,K2,L2=[v/Z for v in rest]
    return (U2-U**2+K2-K**2)/(a-m+n),L2


def fmt(q):
    h,r=divmod(q.numerator*10**6//q.denominator,10**6)
    return '%d.%06d'%(h,r)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    counts=[lattice(n,t) for n in range(1,13) for t in range(9)]
    print('ordered pairs and maximum fiber',sum(c for c,_ in counts),max(v for _,v in counts))
    print('a b m n (var_u+var_k)/R second_moment_l')
    for a in (40,80,160,320,640):
        n=int(a**.5)+3
        for m in (a-2,a-n):
            b=3*a//2
            print(a,b,m,n,*map(fmt,mass(a,b,m,n)),flush=True)

