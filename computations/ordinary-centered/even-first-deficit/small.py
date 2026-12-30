"""First deficient layer, small B, direct checks. Use the two alphabet identities."""
from functools import cache
from collections import Counter
from math import factorial,prod
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'centered-coefficients'))
from boundary import partitions, positive, vertical, strips
assert __debug__


def determinant(mat):
    if not mat:
        return 1
    if len(mat)==1:
        return mat[0][0]
    return sum((-1)**i*v*determinant([row[:i]+row[i+1:] for row in mat[1:]]) for i,v in enumerate(mat[0]) if v)


@cache
def complete(cyc,D):
    h = [1] + [0]*D
    for c in cyc:
        for j in range(c,D+1):
            h[j] += h[j-c]
    return tuple(h[i]-(h[i-1] if i else 0) for i in range(D+1))


@cache
def char(cyc,nu):
    H=complete(cyc,sum(nu))
    return determinant([[H[v-i+j] if v-i+j>=0 else 0 for j in range(len(nu))]
                         for i,v in enumerate(nu)])


def source(a,s,L,pi):
    ans = 0
    for cyc in partitions(a,a):
        mult = factorial(a)//prod((i**n)*factorial(n) for i,n in Counter(cyc).items())
        H=complete(cyc,L+1)
        ans += mult*sum((-1)**t*H[L+1-t]*char(cyc,nu) for t,nu in vertical((s,)+pi) if t<=L+1)
    assert ans>=0 and not ans%factorial(a)
    return ans//factorial(a)


def twoY(n,alpha,r):
    total=0
    for j,nu in vertical(alpha):
        for k,mu in vertical(nu):
            co=positive(n,mu,0)
            def take(i):
                return co[i-k] if 0<=i-k<len(co) else 0
            total+=(-1)**(j+k)*(take(r)-take(r-1))
    assert total>=0
    return total


@cache
def two_letters(n, alpha):
    return tuple(twoY(n,alpha,r) for r in range(sum(alpha)//2+1))


def three_last_one(a, alpha):
    # s_{a,a,1} in three negative letters via Weyl alternant at (1,u,v).
    n=a+2
    def coeff(schur, d, i):
        if 0<=i<=d:
            return sum(schur[:min(i,d-i)+1])
        return 0
    c=two_letters(n,alpha)
    ans=-(coeff(c,2*a+1,a+1)-coeff(c,2*a+1,a-1))
    for r,nu,sgn in strips(alpha,1):
        if r:
            d=sum(nu)
            c=two_letters(n-1,nu)
            ans+=sgn*(coeff(c,d,a)-coeff(c,d,a-r))
            if r==1:
                c=two_letters(n,nu)
                ans-=sgn*(coeff(c,d,a)-coeff(c,d,a-1))
    assert ans>=0
    return ans


def cases():
    for B in range(4,12):
        for a in range(6,2*B-1,2):
            L=a-B
            for s in range(3,a//2+1):
                if not -1<=L<=s-1:
                    continue
                for pi in partitions(a+1-2*s,s):
                    yield a,s,B,L,pi


def main():
    n=fail=0
    for a,s,B,L,pi in cases():
        n+=1
        m=source(a,s,L,pi)
        target=twoY(a+1,(s+L,s)+pi,L+1) if L>=0 else twoY(a+2,(a+s-1,s)+pi,a)
        label='J1' if L>=0 else 'J2'
        if m>target:
            assert L==0
            target=three_last_one(a,(a+s,s)+pi)
            label='J2'
            fail+=1
        print(a,s,B,L,pi,m,label,target,flush=True)
        assert m<=target
    assert n == 173
    print("cases",n,"requiring J2 at L=0",fail)


if __name__=="__main__":
    main()
