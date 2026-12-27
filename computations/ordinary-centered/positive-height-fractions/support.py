"""Numerical tests for the two simultaneous logarithmic gains.
Integer arithmetic for interval boundaries, 260-place Decimal for logs.
"""
from decimal import Decimal as D, localcontext
from random import Random
from functools import cache

assert __debug__
rng=Random(3811)


def log1p(x):
    assert x>=0
    if x<D('1e-83'):
        return x-x*x/2+x**3/3
    return (1+x).ln()


@cache
def log_width(Z,N):
    return D(Z).ln()-44*D(N).ln()


def check(N,a,Z,F,R,n,shared,lossfraction):
    Np=D(N)
    L=N**26
    K=N**12
    c=a//N**10
    assert Z>=N**50 and Z<=a and L*F*Z>=N*a and L*(F+R)<=c
    W=log_width(Z,N)
    B=(D(n)-D(198*a)/N)*R/(F*W)
    fixed=20*L*F+D(20*K*a)/(L*F)
    if B<fixed:
        return 0
    # For a joint use take the tightest permissible final gap width.
    A=fixed+(B-fixed)*lossfraction
    p0=int((1+2/Np)*(A-fixed)/K)
    M=L*R//K
    s=(N*n-8*a)//(N*L*(F+R))
    assert s>0 and N*s<=Z
    base=p0+M+2
    assert base+3*s<=(1+2/Np)*A/K
    log_support=(M-1)*log1p(D(3*s)/base)/3
    assert log_support>=(1+150/Np)*W
    first=D((M-1)*s)/(base+3*s)
    lower=(1-6/Np)*R*(D(n)-D(9*a)/N)/(F*A)
    assert log_support>=first>=lower>=(1+150/Np)*W
    if not shared:
        return 1
    width=int(A*(1+76/Np))+1
    if width>a:
        return 1
    w=rng.choice([1,L,L+1,width//N,width,N**4*width,N**10*a])
    t=(N-10)*w//(L*N)
    second=(M-1)*log1p(D(3*t)/(base+3*s))/3
    bound=(1+50/Np)*R*log1p(D(w)/width)-1
    assert second>=bound
    joint=(M-1)*log1p(D(3*(s+t))/base)/3
    assert abs(joint-log_support-second)<=max(D('1e-28'),joint*D('1e-60'))
    assert joint>=(1+150/Np)*W+bound
    return 2


def interval(N,a):
    L=N**26
    c=a//N**10
    F=N**5
    start=F
    stops=[]
    count=0
    raw_sum=0
    denominator=0
    while True:
        R=(F+N-1)//N
        if L*(F+R)>c:
            break
        assert F<=N*R<=2*F and L*R%N**12==0
        if count%2048==0:
            stops.append((F,R))
        count+=1
        raw_sum+=F
        denominator+=L*R
        old=F
        F+=R
    if not count:
        assert a<N**50 and a//N**40<N**5
        return
    stops.append((old,F-old))
    assert denominator==L*(F-start) and F>a//N**40
    assert L*raw_sum<=(N+1)*c
    total=shared=0
    for Z in sorted({N**50,min(a,N**52+7),a}):
        if Z>a:
            continue
        # Quantitative lower bound on log span accounting for rounding.
        W=D(Z).ln()-44*D(N).ln()
        first=(1+D(2)/N)*max(L*start,D(N*a)/Z)
        assert (D(L*F)/first).ln()>=W
        for f,r in stops:
            if L*f*Z<N*a:
                continue
            for n in ((200*a+N-1)//N-2,a//3,a):
                rate=rng.choice([D(0),D('0.5'),D('0.9999'),D(1)])
                code=check(N,a,Z,f,r,n,f<=a//N**40,rate)
                total+=code>0
                shared+=code==2
    if a>=N**50:
        assert total and shared
    print('N',N,'width bits',a.bit_length(),'bands',count,
          'support bounds',total,'simultaneous bounds',shared)


def clipping(N):
    # Work with a sample of separated intervals from the same sequence.
    a=N**64
    F=N**5
    bands=[]
    while F<=a//N**40:
        R=(F+N-1)//N
        if not bands or F>=2*bands[-1][0]:
            bands.append((F,R))
        F+=R
    count=clipped=0
    for _ in range(80):
        ds=[rng.randrange(a//len(bands)//10,a//len(bands)) for _ in bands]
        us=[rng.randrange(1,x*N**rng.randrange(13)) for x in ds]
        star=max((f for (f,r),d,u in zip(bands,ds,us) if u>=d),default=0)
        L=R=D(0)
        weight=total=0
        for (f,r),d,u in zip(bands,ds,us):
            w=min(D(u),d+D(N**10*a*f)/star) if f<=star else D(u)
            clipped+=w<u
            R+=r*log1p(D(u)/d)
            L+=r*log1p(w/d)
            weight+=w
            total+=f*u
        assert weight<=3*N**11*a and R<=(1+D(1)/N**8)*L+D(2*total)/(a*N)
        assert (1+D(50)/N)*L>=(1+D(40)/N)*R-D(3*total)/(a*N)
        count+=1
    print('clipping tests',count,'truncated groups',clipped)
    assert clipped


if __name__=='__main__':
    with localcontext() as ctx:
        ctx.prec=260
        for N in (4096,4201):
            for a in (N**40,N**50,N**58+31):
                interval(N,a)
        # The separate clipping test has comfortably separated bounds.
        ctx.prec=100
        clipping(4096)
