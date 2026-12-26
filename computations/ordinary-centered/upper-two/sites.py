"""Full site, core and row bookkeeping including the moving basis."""
from math import comb
from itertools import product


def frame(f,n):
    if f==2:
        return 4,4*n-1,8*n-1
    assert n==2
    h = 3*f-1
    return (f-1)*h,2*f-1,2*h


def check(f,n,s,e,y,H,E):
    k = 2*n
    R = (3-k)*(s+e)+y+(k-1)*e+H-E
    assert R>=0
    Q = comb(k,3)+f*k
    core = R+2*f*k
    u,v,d = frame(f,n)
    assert n*u+3*v+1==f*d
    # Include extra homogeneous clearing factors from both sectors.
    alpha,beta = H+1,E+2
    # Evaluate those factors on the moving columns as well.
    core += n*alpha+3*beta
    U,V = u*core+alpha,v*core+beta
    b0 = s+e+Q+n*U+V
    chi = comb(k-1,3)+f*(k-1)-f+(n-1)*U+V
    m = d*core-k
    assert f*m==(3-k)*b0+y+(k-1)*e+k*chi+H-E
    z,j,c = 71,5*b0,7*b0
    N = z+n*j
    a = N+c+s+e
    b = a+1
    total = y+(k-1)*e+(k-2)*N+k*c
    J = j+1+s+e-b0+chi
    C = c+(n-1)*j-chi-(n-1)*J
    assert min(J,C)>0 and n*J+C==b-b0-z
    assert k*(chi+(n-1)*J+C)+(k-2)*z+y+(k-1)*e==total
    assert f*m+z+n*J+3*C==(3-k)*b+total+H-E


def budgets(f,n):
    k = 2*n
    assert comb(f,2)>=f-1
    for degree,loss in [(3,1),(4,f),(2,f),(1,1),(3,1)]:
        assert comb(f+degree-1,degree)-comb(f+degree-3,degree-1)>=loss
    if f>=3 and n>=3:
        target = f*comb(k,2)+comb(f+2,3)-2-f*f-k*k
        source = comb(f,2)+1
        assert target>source
    if f==2 or n==2:
        assert comb(f+n-1,n)+comb(f+2,3)-f*f-comb(f,2)>0


if __name__ == "__main__":
    count = 0
    for f in range(2,5):
        for n in range(2,80):
            budgets(f,n)
            if f!=2 and n!=2:
                continue
            k = 2*n
            for s,e,h in product(range(4),range(5),range(4)):
                check(f,n,s,e,(k-2)*s,(1+h)*s,s)
                count += 1
    print("234 pivot and gain checks")
    print("full degree identities with clearing shifts",count)
