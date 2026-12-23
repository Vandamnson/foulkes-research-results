"""Compare the central scalar from blocks with an independent product expansion."""
from functools import cache
from itertools import product
from fractions import Fraction as Q
from math import comb, factorial, prod
from collections import Counter
from identity import active, shifts, add


@cache
def parts(n,cap):
    if n==0:
        return [()]
    return [(i,)+p for i in range(min(n,cap),0,-1) for p in parts(n-i,i)]


def centralizer(p):
    return prod(i**m*factorial(m) for i,m in Counter(p).items())


@cache
def character(shape,cyc):
    # Weyl extraction of a power sum.
    z = Counter({(0,)*len(shape):1})
    for t in cyc:
        y = Counter()
        for key,w in z.items():
            for i in range(len(shape)):
                y[key[:i]+(key[i]+t,)+key[i+1:]] += w
        z = y
    return sum(s*z[add(shape,q)] for q,s in shifts(len(shape)))


def scalar(j,eps,z,sigma,theta):
    def weights(k):
        return comb(k+j-1,j-1) if k>=0 else 0
    A = z*weights(j-1)-j
    B = z*weights(j+1)-j
    assert A*B
    @cache
    def W(a,b):
        out = Counter()
        for l in range(1,a+b+1):
            if a%l or b%l:
                continue
            u,t = a//l,b//l
            base = eps**(l-1)*z**l*weights(j+t-u)/l
            for p,q in product(parts(u,u),parts(t,t)):
                out[tuple(i*l for i in p),tuple(i*l for i in q)] += base/(centralizer(p)*centralizer(q))
        if a and not b:
            out[(a,),()] -= Q(j,a)
        if b and not a:
            out[(),(b,)] -= Q(j,b)
        if a==b:
            out[(a,),(b,)] -= Q(1,a)
        return {k:v*factorial(a)*factorial(b)/(A**a*B**b) for k,v in out.items()}

    @cache
    def J(h,v):
        if h+v==0:
            return {((),()):Q(1)}
        out = Counter()
        # Mark the first red label when there is one, the first blue otherwise.
        red,blue = int(h>0),int(h==0)
        for a in range(red,h+1):
            for b in range(blue,v+1):
                n = comb(h-red,a-red)*comb(v-blue,b-blue)
                for (p,q),u in W(a,b).items():
                    for (r,s),k in J(h-a,v-b).items():
                        out[tuple(sorted(p+r)),tuple(sorted(q+s))] += n*u*k
        return out
    h,v = sum(sigma),sum(theta)
    val = sum(character(sigma,p)*character(theta,q)*u for (p,q),u in J(h,v).items())
    f = character(sigma,(1,)*h)*character(theta,(1,)*v)
    return val/f,val*A**h*B**v/(factorial(h)*factorial(v))


def corners(shape):
    for i,n in enumerate(shape):
        if i==len(shape)-1 or n>shape[i+1]:
            yield tuple(k for k in shape[:i]+(n-1,)+shape[i+1:] if k)


if __name__ == "__main__":
    z = Q(1,4)
    print("j sign exact product checks")
    for j in [2,3]:
        for eps in [-1,1]:
            total = 0
            for h in range(4):
                for v in range(4-h):
                    for sigma,theta in product(parts(h,h),parts(v,v)):
                        val = scalar(j,eps,z,sigma,theta)[1]
                        expected = sum(w*z**n for (n,_),w in active(j,eps,sigma,theta).items())
                        assert val==expected
                        total += 1
            print(j,eps,total)
    print("j sign labels corner ratios maximum |ratio-1| < 10^(-k), k")
    for j in (12,20):
        for eps in [-1,1]:
            values = {}
            ratios = []
            for w in range(7):
                for h in range(w+1):
                    for a,b in product(parts(h,h),parts(w-h,w-h)):
                        v = scalar(j,eps,z,a,b)[0]
                        assert v>0
                        values[a,b] = v
                        ratios.extend(abs(v/values[c,b]-1) for c in corners(a))
                        ratios.extend(abs(v/values[a,c]-1) for c in corners(b))
            k = 0
            while 10**(k+1)*max(ratios)<1:
                k += 1
            assert k>=4
            print(j,eps,len(values),len(ratios),k)
