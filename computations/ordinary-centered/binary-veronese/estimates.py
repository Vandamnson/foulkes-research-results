"""Check the two diagonal cases and the exact weights after the incidence filtration."""
from itertools import product
assert __debug__


def parameters():
    for s in range(4,24):
        for k in sorted({1,s//2,s,s+1,3*s}):
            for u in sorted({0,k//2,k-1}):
                for i in range(1,min(k,s)+1):
                    D,T = s+u+k,(u+i)*(k-i)
                    total = (s+u)*(s+k)
                    assert s*D+T-i*(u+k+i)==total-2*i*(u+i)
                    assert total-T>=s*s
                    yield s,u,k,i,D,T,total


def diagonal():
    zeroth = later = 0
    for s,u,k,i,D,T,total in parameters():
        # Suppress common -p. Increasing q first becomes possible at the
        # first admissible integer. The final residual decreases with q.
        delta = u+k+i
        for q in {s-i+2,(s-1)//2}:
            if q<s-i+2:
                continue
            w = (s-i)*delta+s*(s-i)-2*q+2*s*(q-s+i-1)
            assert w+T==total-2*q-2*i*(u+i)+2*s*(q-s+i-1)
            assert w+T<total-s*s+2*s*q
            zeroth += 1
        for h in range(i+1,min(s,delta)+1):
            x = h-i-1
            for l in range(s-h+1):
                d,Z = s-h-l,h+l
                for q in {d+x+2,(s-1)//2}:
                    if q<d+x+2:
                        continue
                    for v in {s,Z-i+1}:
                        w = ((s-i)*(u+k-1-x)+i*x+d*(s-d+1)+s*(d+x)
                             -2*q+2*v*(q-d-x-1))
                        assert w+T==total-2*q-Z*(Z+1)+2*v*(q-d-x-1)+i*(1-2*u-i+2*x)
                        resid = -2*q-d*d-Z-2*s-2*(s-i)*x-i*(i-1)-2*i*u
                        assert w+T<=total-s*s+2*s*q+resid and resid<0
                        later += 1
    print("diagonal at h=0",zeroth,"at h>0",later)


def repeated():
    nword = negative = lone = 0
    for s,u,k,i,D,T,total in parameters():
        q = (s-1)//2
        for j in range(s+1):
            n = s-j
            for t in (0,1):
                r = i-t
                if r>n or t>j:
                    continue
                for R,P in product({0,r*(n-r)}, {-2,0,n*q}):
                    # Only P=p+2*d2 appears here. Both endpoints of R
                    # and the largest allowed value of P are included.
                    e = (n-r)*(D-t)+r*(s-i)-P-2*R
                    deg = e+(j-t)*(D+1-j)+T
                    assert deg==total-P-j*(j-1)-2*i*(u+i)-2*R-2*t*(n-r)
                    assert e>=n*(s-i)-P
                    if e<0:
                        assert i>s-q and -e-1<=n*(q-s+i)<=i*i
                        deg += 2*(-e-1)
                    assert deg<=total-P-j*(j-1)
                    nword += 1
                    negative += e<=-2
                    lone += t==1
    print("word endpoints",nword,"negative degrees <= -2",negative,"t=1",lone)


def crossing():
    count = 0
    for L in range(5,180):
        for q in range(2,L//2+1):
            assert (L-2)*(L-1)+2>L*(L-2*q)
            for z in {1,2,L//2,L-2}:
                for v in {z,L-2,2*L-4}:
                    j = v+2
                    assert j*(j-1)-2*v==v*(v+1)+2>z*(z+1)
                    count += 1
    print("exterior costs",count)


if __name__=="__main__":
    diagonal()
    repeated()
    crossing()
