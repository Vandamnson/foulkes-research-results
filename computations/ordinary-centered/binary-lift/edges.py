"""Integer tests of the two-unit bound, the growth recurrence and the finite edge."""
from math import comb, isqrt
from column import binary
from characters import partitions


def growing(N,hooks):
    v = [1]+[0]*N
    for h in hooks:
        for i in range(h,N+1):
            v[i] += v[i-h]
    return v


def averaged(d,n):
    l = n//d
    return d*((n+1)*(l+1)-d*l*(l+1)//2)


def triangular():
    cases = controls = 0
    for n in range(801):
        for d in range(1,50):
            assert averaged(d,n)<=averaged(d+1,n)
            cases += 1
            controls += int(d*(1+n//d)>(d+1)*(1+n//(d+1)))
    print("Two unit factors",cases,"one-unit failures",controls)
    assert controls>0


def growth():
    N = 500
    count = 0
    for e in range(1,9):
        for tail in partitions(e,e):
            lengths = [w-j+sum(row>j for row in tail[i+1:])
                       for i,w in enumerate(tail) for j in range(w)]
            for L in (0,1,7):
                common = list(range(1,N+1))+lengths
                H = growing(N,common+list(range(2,L+e+1)))
                lower = growing(N,list(range(2,N+1))+lengths+list(range(1,L+1)))
                for n in range(1,N+1):
                    u = 1+isqrt(n-1)
                    if n>=4*u:
                        assert H[n]>=2*H[n-4*u]
                    delta = H[n]-lower[n]
                    assert delta>=(H[n-L-1] if n>L else 0)
                    assert (delta>0)==(n>L)
                    count += 1
    print("Leading differences and growth tests",count)


def small(a,L,e):
    h = a-2-L
    R = a-L-e
    start = 1+comb(R,2)+comb(e,2)
    assert a>=64 and 16*(L+e)<=a
    S,T = binary(a,2*a,h,e),binary(2*a,a,h,e)
    hi = 2*a
    H = growing(hi,list(range(1,hi+1))+list(range(1,e+1))+list(range(2,L+e+1)))
    lower = growing(hi,list(range(2,hi+1))+list(range(1,e+1))+list(range(1,L+1)))
    misses = 0
    for J in range(-1,hi+1):
        m = start+J
        diff = T[m]-S[m]
        if 2*J<a:
            assert (diff>0)==(J>L)
            assert diff>=0
            if J<0:
                assert S[m]==T[m]==0
        if J<0:
            continue
        bound = sum(a**(64*k)*H[J-(a*k+1)//2] for k in range(1,2*J//a+1))
        error = abs(diff-H[J]+lower[J])
        assert error<=bound
        misses += int(error!=0)
    print("a L e",a,L,e,"estimates",hi+1,"nonzero errors",misses)


def large():
    # Parameter test only. No multiplicity is computed at this size.
    a = 2**36
    J = (a//(2048*36))**2
    assert J>8*a
    assert 2048*(1+isqrt(J-1))*36<=a
    assert 2048*(1+isqrt(J))*36>a
    print("Second interval arithmetic at a",a,"J",J)


if __name__=="__main__":
    triangular()
    growth()
    for args in [(64,0,3),(80,1,4),(96,2,4)]:
        small(*args)
    large()
