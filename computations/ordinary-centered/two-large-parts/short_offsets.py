"""Independent small checks for the graded presentation, supports and pair parameters."""
from collections import Counter
from functools import lru_cache
from math import comb

assert __debug__


@lru_cache(None)
def gaussian(n, t):
    if min(n, t) < 0:
        return ()
    a = [1] + [0] * (n*t)
    for i in range(1, n+1):
        for j in range(n*t,t+i-1,-1):
            a[j] -= a[j-i-t]
        for j in range(i,n*t+1):
            a[j] += a[j-i]
    assert sum(a) == comb(n+t,t)
    return tuple(a)


def bracket_g(m, n, t):
    if m==0 or min(n,t)<0:
        return Counter()
    result=Counter()
    for j, f in enumerate(gaussian(n,t)):
        for r in range(abs(m)):
            result[2*j + 2*r - n*t - abs(m) + 1] += f if m>0 else -f
    return result


def presentation():
    count=0
    for s in range(2,18):
        for v in range(1,s):
            for j in range(0,v+4):
                lhs = bracket_g(s+v,s,j-1)
                lhs.subtract(bracket_g(v,s,j))
                lhs.subtract(bracket_g(j-v,s-1,j))
                assert not any(lhs.values())
                count+=1
    return count


def supports():
    counts=Counter()
    for d in range(2,65):
        for r in range(1,d):
            t=d-r-1
            k=2*d
            for c in range(1,d+3):
                for z in range(1,2+t//c):
                    T=(c+2)*z
                    assert z<=d-1
                    assert 4*d-z-T > 4*(d-T+2*z)-1
                    assert k-z>2+t
                    assert z*c-t+(k-z)//2>c
                    counts["residual"]+=1

                    if c<5 or z>=3:
                        upper=1+r+c+(c+t)+(c+t-z*(c-1))
                        assert min(upper,2*c+d+z+(c-1)*(c-2)//2)<max(2*d+2,d+14)
                        counts["width"]+=1
    return counts


def parameter_check(alpha,r,B,h,i,k):
    d=h-i
    n=(h-1)*B+k-i+2-alpha
    S=n+B-1
    M=n+i
    R=h*B+k-r
    m0=R-alpha
    if m0<48 or M<=r or 2*R<11*alpha:
        return None
    assert M<=R-alpha and M==m0+2+r-B
    assert k>=4
    e=n-d+1
    if k>=B+2*d-2:
        eps=(k-B)%2
        t=B+d-2+eps
        assert e>=t and e-1+t==S-1+eps and k+B>=3
        sigma=k+B-1-S
        if sigma>=0:
            assert e-1-t>=sigma and B<=alpha-1
        assert k+B+2*d-2+eps<=2*S
        return "long"
    if r==3:
        assert h==2 and i==1 and n==2*B-alpha and k+B<S
        return "endpoint"
    assert h>=3
    bound=k+B+i-1
    T=n+1
    if k>=d:
        if h==4:
            u=max(3,2*d)
            q=3*B-alpha-9
        elif h==3:
            assert r==4
            u=5-i
            q=2*B-5-alpha if bound<=2*B else B+1
        else:
            u=1
            q=bound
        u += (k-d+1-u)%2
        L=n-h+3-u
        q0=L+T-S
        q += (q0-q)%2
        assert d+u-1<=k<=S and 1<=L<=S and 1<=u<=e
        assert 1<=q<=q0 and q+bound<=S-1
        assert (q>=bound if u<=2 else u*q>=d*bound)
        return "single"
    assert h==r-1
    K=B-k
    u=4+(K-i-3)%2

    A=T-u+1-d
    J=e-d
    q1=A+J-S
    q2=q1+e-S+1
    assert i+u-1<=K<=S and (i+u-1-K)%2==0
    assert 1<=A<=S and 1<=J<=S and 1<=e<=S-1 and bound<S
    assert 1<=q2<=S-4 and q2<q1<=S-1 and u*q2>=d*(d+1)
    return "double"


def pairs():
    counts=Counter()
    for a in (2,5,8,9,10,11,12,13,17,21,50):
        for r in range(3,43):
            for b in (*range(r+2,r+13),r+15+a,3*r+8+a):
                for h in range(r-1,1,-2):
                    for i in range(1,h):
                        d=h-i
                        low=(r-h)*b-r+2
                        stop=b+2*d-2
                        for k in list(range(low,stop))+[max(low,stop),b*3+low+1]:
                            case=parameter_check(a,r,b,h,i,k)
                            if case:
                                counts[case]+=1
    return counts


if __name__=="__main__":
    print("presentation",presentation())
    print("support bounds",sorted(supports().items()))
    print("pairs",sorted(pairs().items()))
