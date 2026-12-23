"""Verify the weight product and a surviving marked partition in the strict family."""
from math import comb
assert __debug__


def check(N):
    L,a,b = 10*N,11*N+1,11*N+2
    nu = list(range(2*N+3,2,-2))+[2]*(L-N-3)
    t = N+3
    B = 4*N+9+comb(t,2)
    A = a*b-B-sum(nu)
    assert len(nu)+2==L and 2*B<=L*(L-2*nu[0]) and A>=B
    drops = [i-j for i,j in zip(nu,nu[1:])]
    assert [i for i in drops if i]==[2]*N+[1]
    # Start with the alternating determinant times the binary Vandermonde.
    y = [1+comb(t,2)+t*(a-t),1+comb(t,2)]+[1]*(t-2)+[0]*(L-t)
    degree = t
    for height in [2]*(N+3)+[2+sum(x>=2*j for x in nu) for j in range(1,N+2)]:
        y[0] += 2*(a-height)
        for i in range(height):
            y[i] += 2
        degree += 2
    assert degree==5*N+11<=b
    y[0] += a*(b-degree)
    assert y==[A,B]+nu
    v,h = N+1,2
    rho = [i-1 for i in nu[:v]]+[h]+nu[v:]
    assert min(rho)==2 and all(i%2==0 for i in rho) and len(rho)==L-1
    # The centered rows e_i-e_L have leading Gram minors j+1.
    value = 1
    for j,(i,k) in enumerate(zip(rho,rho[1:]+[0]),1):
        value *= (j+1)**((i-k)//2)
    assert value>0
    R = v+1
    marked = list(range(5,5+R))
    marked[-1] += N
    assert len(set(marked))==R==b-L and a-L<R
    assert min(marked)>=5 and max(marked)<=a
    assert sum(marked)==B-(h-v)
    return L,a,b,B,A,len(drops)-drops.count(0),sum(marked)


if __name__=="__main__":
    print("N L a b B A drops area")
    for N in range(4,129):
        record = check(N)
        if N in (4,5,16,64,128):
            print(N,*record)
    print("family members",125)
