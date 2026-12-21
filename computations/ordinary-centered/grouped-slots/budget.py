"""Integer checks of the three-set bounds, including the explicit full-height examples."""
from math import isqrt


def allocation(n,k,q,h):
    J=k.bit_length()-1
    assert q in (1,2) and k==2**J and k//q>=h-1>=q+1
    small=[sum((3*j+f)*(k>>j) for j in range(J+1)) for f in (1,2,3)]
    L,r=divmod(n-sum(small),3*k)
    assert L-2>3*J+3
    sizes=[s+k*(L+2*(f-2))+min(k,max(0,r-(f-1)*k))
           for f,s in enumerate(small,1)]
    assert sum(sizes)==n and sum(small)<30*k
    if J==298:
        assert 3*10**9<L<3*10**10 and all(32*n<100*s<35*n for s in sizes)
    M=L+3 if q==1 else isqrt(L+2)+1
    assert (M-1)**q<L+3<=M**q
    high=2*q*n*M
    seen=1+q*h*high//k
    assert max(seen,2*q*M)<=k
    # Check all triangle inequalities at the worst admissible endpoints.
    assert all(200*s<=169*(n-s) for s in sizes)
    assert high*h<=n*200*k
    return L,M,high,seen


def stress():
    trials=odd=0
    for J in (56,64,96,160,240,320):
        k=1<<J
        n0=sum((3*j+f)*(k>>j) for f in range(1,4) for j in range(J+1))
        for L in (J*J,2*J*J):
            for r in (0,1,k-1,k,k+1,2*k,3*k-1):
                n=n0+3*k*L+r
                for q in (1,2):
                    l,m,_,_=allocation(n,k,q,J)
                    assert l==L
                    trials+=1
                    odd+=n%2
    print("Layouts, odd slot counts",trials,odd)


def explicit(a,q):
    n=4*a
    r=q+2
    k=1<<((a//10**10).bit_length()-1)
    y=10**(40//q)
    u=y**q//10**6
    assert u==10**34 and a==10**(len(str(a))-1)
    row2=a*a//10**6
    row3=a*y
    row1=n*a-row2-q*row3-(a-r)
    assert row1>=a*a>=row2 and row2>row3>4
    assert n*200*k<=row2//4 and 200*k<=a
    l,m,high,seen=allocation(n,k,q,r)
    assert high<=row3//2 and n*100*k<=row2-row3
    _,m0,source,_=allocation(a,k,q,r)
    if a==10**100:
        assert k==2**298 and max(m,m0)<=(4*10**10 if q==1 else 2*10**5)
    assert source<=row3//2 and a*100*k<=row2-row3
    # For n=4a and lower rows all ones, each retained upper Weyl
    # factor exceeds gamma_i/(4n). Bound log10 losses by integers.
    assert (16**r)*24<=10**7 and 6**r<=10**4
    assert 34*(n-r)-7*n-2*r*(len(str(a))-1) > (38+60)*a
    print("q, log10(a), J, L, M, max singleton load, minimum decimal gain per a",
          q,len(str(a))-1,k.bit_length()-1,l,m,seen,60)


if __name__=="__main__":
    stress()
    for q in (1,2):
        for e in (100,120,180):
            explicit(10**e,q)
