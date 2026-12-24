"""Size and normalization checks for squares near and above the transition."""
from decimal import Decimal as F,localcontext
from math import isqrt
from fractions import Fraction as Q
assert __debug__


def check(k,tau,g):
    a=2**k
    b=a+g
    with localcontext() as ctx:
        ctx.prec=k+30
        loga=F(a).ln()
        B=int((a*a)/(loga*loga))
        R=F(a*a)/B
        m=R.ln()+tau if tau is not None else loga
        w=isqrt(int(a*m))
        D=w*w
        A=a*b-B-D
        j=b-2
        assert w<=a-2 and A>=B>=w
        assert w<=a/loga**9
        assert w*w<=a*m<(w+1)**2
        # For the square the variation in (4) is explicit.
        pairs=(j-w)*D
        centered=Q(w**3)-Q(D**2,j)
        assert centered==Q(w**3*(j-w),j)
        Z2=1+Q(centered+pairs,j*j-1)
        assert Z2>=Q((j-w)*D,j*j-1)
        assert all(N*(a+b-N-1)-B-D>=B for N in range(a+1,b+1))
        if tau is not None:
            assert abs(F(D)/a-R.ln()-tau)<F(2*w+1)/a
        with localcontext() as reduced:
            reduced.prec=45
            step=sum(max(F(0),F(D)/N-(F(N*N)/B).ln()) for N in range(a+1,b+1))
            single=g*max(F(0),F(D)/a-R.ln())
            assert 0<=single-step<=g*(g+1)*(F(D)/a+2)/a+F("1e-38")
            return F(D)/a,(F(D)/a+1)**2*w/a,F(w)*loga**9/a,step


if __name__=="__main__":
    print("tau gap log2(a) D/a h(1+D/a)^2/a h(log a)^9/a log ratio prediction")
    for tau in (-1,0,1,None):
        for k in (192,384,768):
            for g in (1,3):
                print(tau if tau is not None else "above",g,k,*[format(u,".7g") for u in check(k,tau,g)])
