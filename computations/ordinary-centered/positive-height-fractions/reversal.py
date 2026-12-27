"""Recover the unrecorded linear count and the two sets of marks.
Also check the arithmetic of positive-source witnesses at sparse heights.
"""
from random import Random

assert __debug__
rng=Random(77791)


def number(j,k,v,N,a):
    if v is None:
        return 0
    return ((j-k)*N-8*a)//(N*v)


def reverse(ones,j,z,t,l,v,N,a):
    def post(k):
        return k+z-2*l-1-t-number(j,k,v,N,a)
    low=0
    high=j
    while low<high:
        middle=(low+high)//2
        if post(middle)<ones:
            low=middle+1
        else:
            high=middle
    assert post(low)==ones and (not low or post(low-1)<ones)
    return low


def check(N,a,g,use_support):
    u=a//N
    U=a//N**7
    i=a+g
    h=(200*a+N-1)//N
    j=rng.randrange(h,a+1)
    k=rng.randrange(j-h+3)
    z=i-j
    Z=min(z,a)
    F=N**5
    R=(F+N-1)//N
    band=N**26*F
    limit=N**26*(F+R)
    assert limit<a//N**10 and band*Z>=N*a
    end=a-4*u-1
    w=min(g,end+N**10*a)
    t=(N-10)*w//(N*N**26)
    delta=g*F
    l=10+(8*delta+U-1)//U
    v=limit if use_support else None
    s=number(j,k,v,N,a)
    e=z-2*l-1-t-s
    assert s>=0 and e>=2*(t+s)
    # One repeated old upper group, and one peak value in the chosen band.
    width=N**26*R//N**12
    newlevel=band+rng.randrange(width)
    E=(newlevel-1)*s
    y=rng.randrange((a+N-1)//N,2*u+1)
    x=i-2*u-e-s-E-y
    assert k*N+4*a<=N*x<N*a and y<=4*u and x!=y
    original=reverse(k+e,j,z,t,l,v,N,a)
    assert original==k
    s0=number(j,original,v,N,a)
    actual_y=j+2*l+1-2*u+t-(newlevel-1)*s0-x
    assert actual_y==y and x+y+e+newlevel*s==i-2*u
    assert j-1-F+z-2*l-1==i-F-2*(l+1)
    # An individual small mark has the same unique recovery.
    if t:
        sample=min(t,U//limit)
        D=sample*limit+9*a//N**9
        mark=(a+N**9-1)//N**9
        other=D-sample*newlevel-mark
        assert a//N**10<mark<other<4*u
        assert D-mark-(D-mark-other)//newlevel*newlevel==other
    return s,t,k


def family(N,n):
    # h/a=200/N exactly. The denominator in the large sides is chosen
    # so the area test has a factor of slack.
    a=8*N**50*n
    b=2*a
    h=200*a//N
    v=2*n
    d=v*(h-1+b-v)
    m=v+v*(b-v)
    P=(m-v)//(a//N**10+1-v)
    assert h*N==200*a and 2*v<h<=a
    assert a*b-d>=m>b and N**50*d<=a*a and N**40*P<=a
    assert d==m+(h-2)*v and (b-v)%2==v%2==0
    print('positive family N',N,'n',n,'height fraction 200 /',N,
          'prefix count',P,'width bits',a.bit_length())


if __name__=='__main__':
    total=both=linear=0
    for N in (4096,4111,10000):
        a=N**62+77
        for g in [N**32,N**50,a//3,2*a,a*N**8]:
            for _ in range(40):
                s,t,k=check(N,a,g,rng.randrange(2))
                total+=1
                both+=s>0 and t>0
                linear+=2*k>a
    assert both and linear
    print('recovered',total,'same band used twice',both,
          'more than a/2 old linear sites',linear)
    for N in (4096,5000,10**5,10**10):
        for n in (1,10**9):
            family(N,n)
