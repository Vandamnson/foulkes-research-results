"""Ordinary endpoint checks via the transposed transverse character."""
from functools import cache
from itertools import permutations,product
from math import factorial
assert __debug__


def repunit(x,shift,n):
    # x times 1+t+...+t^(n-1) where t=2^shift.
    if n<=0:
        return 0
    if n==1:
        return x
    y = repunit(x,shift,n//2)
    y += y<<(shift*(n//2))
    return y if n%2==0 else y+(x<<(shift*(n-1)))


def ordinary(n,c,nu):
    # Substitute x*y_i for the transverse variables after applying omega.
    # The desired power of x becomes B+|nu|. All powers are nonnegative.
    q,p = nu[0],sum(nu)
    tau = tuple(sum(t>=i for t in nu) for i in range(1,q+1))
    # At x=1 the unsigned site counts are at most the number of ordered
    # strings in an alphabet of size 2^q*(c+1). Allow both reciprocal
    # factors per letter, denominator signs, and the 1-x difference.
    bound = ((2**q*(c+1))**n*(p+q+2)**(2*q)*factorial(q)*2)
    bits = bound.bit_length()+3
    base = 1<<bits

    @cache
    def site(r,w):
        if r==0:
            return int(not any(w))
        v = 0
        for j in range(1,r+1):
            for letters in product(*(range(1+int(z>=j)) for z in w)):
                m = sum(letters)
                if m>c:
                    continue
                child = site(r-j,tuple(z-j*l for z,l in zip(w,letters)))
                term = repunit(child,bits*j,c-m+1)<<(bits*j*m)
                v += (-1)**((j-1)*m)*term
        y,rem = divmod(v,r)
        assert not rem and y>=0
        return y

    @cache
    def remove(i,w):
        if i==0:
            return site(n,w)
        j = i-1
        return sum((-1)**l*repunit(remove(i-1,w[:j]+(w[j]-l,)+w[j+1:]),bits,l+1)
                   for l in range(w[j]+1))

    ans = 0
    for perm in permutations(range(q)):
        sign = (-1)**sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
        target = tuple(h+v-i for i,(h,v) in enumerate(zip(tau,perm)))
        if min(target)>=0:
            ans += sign*remove(q,target)
    ans *= 1-base
    out = {}
    for B in range(q,(n*c-p)//2+1):
        # Centered digit extraction tolerates earlier signed coefficients.
        digit = (ans>>(bits*(B+p)-1))+1
        val = ((digit//2+base//2)%base)-base//2
        assert 0<=val<=bound
        out[B] = val
    remove.cache_clear()
    site.cache_clear()
    return out


# (a,gap,missing at source,number of twos or threes,number of threes)
CASES = [(16,1,0,6,0),(18,1,1,5,0),(18,2,0,6,1),(19,1,1,5,1),
         (21,1,2,6,1),(22,2,2,8,1)]


def shape(a,g,h,r,t):
    b,L = a+g,a-h
    nu = (3,)*t+(2,)*(r-t)+(1,)*(L-2-r)
    p,q,m = sum(nu),nu[0],b-L
    lo = q if nu.count(q)>=m else q+a*m+1
    hi = ((L-3)**2-(q+m)**2)//2-p
    old = min(i+2*(q-i)+sum(abs(x-i) for x in nu)+i*m+2*(i==2)
              for i in range(2,q+1,2))
    return nu,lo,hi,old


if __name__=="__main__":
    count = positive = outside = 0
    print("a b L q old cost B_min B_max S(B_max) T(B_max) positive sources")
    for args in CASES:
        a,g,h,r,t = args
        b,L = a+g,a-h
        nu,lo,hi,old = shape(*args)
        assert hi>=lo
        S,T = ordinary(a,b,nu),ordinary(b,a,nu)
        checks = range(lo,hi+1)
        assert all(0<=S[B]<=T[B] for B in checks)
        n = sum(S[B]>0 for B in checks)
        count += len(checks)
        positive += n
        if old>a:
            outside += n
        print(a,b,L,nu[0],old,lo,hi,S[hi],T[hi],n,flush=True)
    print("comparisons",count,"positive sources",positive,"positive outside old cost",outside)
