"""Check the order-one shift including the cutoff shell with a single large coordinate."""
from math import exp,expm1,log,comb
assert __debug__


def shell(a,eps):
    # k=1. Two continuous directions of unequal scales and unit limiting means.
    # We tilt at -1.3 and -0.6 instead, normalizing the total mass to one.
    d=a-1
    R=1+d**.76
    U=1+d**.60
    v=log(1.3*.6)
    x,y=1.3/R+v/d,.6/U+v/d
    z=a/(R*U)*exp(v)
    assert 0<z<.5 and x>0 and y>0
    total=0.
    mark=0.
    for j in range(1,45):
        X,Y=x*j,y*j
        # Sum over u+t<=d by first summing t. Use stable differences.
        def edge(n):
            small=min(X,Y)
            return exp(-n*small)*expm1(-(n+1)*abs(X-Y))/expm1(-abs(X-Y))
        allx=expm1(-(d+1)*X)/expm1(-X)
        triangle=(allx-exp(-Y)*edge(d))/(-expm1(-Y))
        extra=edge(d+1)
        w=eps**(j-1)*z**j/j
        total+=w*(triangle*expm1(j*v/d)+extra*exp(j*v/d))
        mark+=w*extra*exp(j*v/d)
    return total,mark,v


def face(a,eps):
    # k=3. At zero tilt, s tends to 0, and the face pressure tends to one.
    d=a-1
    s=a/comb(d+2,2)
    val=-(d+2)*eps*log1p(-eps*s)
    return val,2.


if __name__=='__main__':
    from math import log1p
    print('k=1. Difference, shell contribution, and limiting value')
    for eps in (1,-1):
        for a in [100,1000,10000,1000000,10**9,10**12]:
            result=shell(a,eps)
            print('%+d  %13d   %11.7f  %11.7f  %11.7f'%(eps,a,*result))
        assert abs(result[0]-result[2])<.0001
    print('k=3. Difference and limiting value')
    for eps in (1,-1):
        for a in [100,1000,10000,10**6]:
            val,target=face(a,eps)
            print('%+d  %7d  %11.7f  %3.1f'%(eps,a,val,target))
        assert abs(val-target)<1e-5

