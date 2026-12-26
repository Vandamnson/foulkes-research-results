"""Coupling coefficients for a fixed pair of binary degrees."""
from math import comb,factorial


def order(n,m,D,r,k):
    u=D-r
    return sum((-1)**i*comb(r,k-i)*comb(n-r,i)*comb(u,i)*comb(m-u,k-i)*
               factorial(i)*factorial(k-i) for i in range(k+1))


def check(L):
    lists=tests=segments=0
    for n in range(L+1):
        for m in range(n,L+1):
            for D in range(n+m+1):
                lo=max(0,D-m)
                hi=min(D,n)
                R=range(lo,hi+1)
                p=hi-lo
                assert p==min(n,m,D,n+m-D)
                for k in range(p+1):
                    v=[order(n,m,D,r,k) for r in R]
                    for r,w in zip(R,v):
                        i=r-lo
                        z=(v[i+1]-w)*(n-r)*(D-r) if r<hi else 0
                        if r>lo:z+=(v[i-1]-w)*r*(m-D+r)
                        assert z==-k*(n+m+1-k)*w
                        tests+=1
                    for j in range(k):v=[q-w for w,q in zip(v,v[1:])]
                    assert v and v[0] and len(set(v))==1
                    segments+=len(v)
                lists+=1
    print('degree bound',L,'blocks',lists,'recurrence entries',tests,'intervals',segments)


if __name__=='__main__':
    check(22)
