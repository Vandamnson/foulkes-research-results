"""Limiting count transition and restoration of the omitted secondary powers."""
from math import exp, fsum, log1p, pi, prod

# The first four zeta values needed for the pole at count one.
zeta={2:pi**2/6,3:1.2020569031595943,4:pi**4/90,5:1.03692775514337}


def series(d,z):
    if z==1.:
        return zeta[d]
    assert z<=.98
    return fsum(z**l/l**d for l in range(1,2200))


def dust(d,z,D):
    # All main proportions c_i=1, no positive secondary row limit.
    count=series(d,z)
    price=series(d+1,z)
    lo,hi=0.,10.
    for _ in range(60):
        d0=(lo+hi)*.5
        extra=z*(exp(d0)-1)
        w=(price+extra)**(1/(d+1))
        A=z*exp(d0)/w**d
        if A*d0<D:
            lo=d0
        else:
            hi=d0
    assert abs(A*d0-D)<1.e-11
    return (count+extra)/w**d,w,d0


def transition():
    print("Equal main scales. Columns are d, D, G at one, z at G=1, w, d0.")
    for d in (2,3,4):
        for D in (0.,.45,1.,2.):
            g0=dust(d,1.,D)[0]
            lo,hi=.025,.98
            assert dust(d,hi,D)[0]>1.
            while dust(d,lo,D)[0]>1.:
                lo*=.25
                assert lo>1.e-9
            for _ in range(50):
                z=(lo+hi)*.5
                g,w,d0=dust(d,z,D)
                if g<1:
                    lo=z
                else:
                    hi=z
            assert abs(g-1)<1.e-12
            assert g0>1 and g0<4.
            print(d,D,"%.7f %.7f %.7f %.7f"%(g0,z,w,d0))


def restore():
    # Prescribe the radii and a geometric list. First use the full list
    # to define the slopes and then reconstruct the power sums after a cut.
    tests=0
    r=.57
    x=.21
    L=180
    for c in ((1.,1.),(.65,1.),(.7,.9,1.),(1.,)*4):
        d=len(c)
        for z in (.08,.55,1.):
            for d0 in (0.,.4):
                def power(i,k):
                    return (x*r**k)**i/(1-r**i)
                def C(l):
                    return exp((d0 if l==1 else 0)-
                             fsum(log1p(-(x*r**j)**l) for j in range(L)))
                coeff=[0]+[C(l) for l in range(1,L+1)]
                def P(k):
                    return series(k,z)+fsum((coeff[l]-1)*z**l/l**k
                                           for l in range(1,L+1))
                J=(prod(c)*P(d+1))**(1/(d+1))
                w=[J/v for v in c]
                assert abs(J-P(d+1)/prod(w))<1.e-12
                a=[0]+[coeff[l]*z**l/l**d/prod(w) for l in range(1,L+1)]
                D=d0*a[1]
                div=[0.]*(L+1)
                for l in range(1,L+1):
                    for j in range(l,L+1,l):
                        div[j]+=a[l]
                ts=[fsum(a[l]*s**l/(1-s**l) for l in range(1,L+1))
                    for s in (x*r**i for i in range(L))]
                for k in (0,1,4,11,19):
                    y=d0+power(1,k)
                    u=a[1]*y
                    mu=D+fsum(ts[k:])
                    for l in range(1,13):
                        partial=exp(-fsum(log1p(-(x*r**i)**l) for i in range(k)))
                        omitted=exp((d0 if l==1 else 0.)+
                                     fsum(power(l*h,k)/h for h in range(1,L+1)))
                        assert abs((partial*omitted)/coeff[l]-1)<1.e-12
                    corrected=fsum(div[j]*power(j,k) for j in range(2,L+1))
                    assert abs((corrected+a[1]*y)/mu-1)<1.e-12
                    assert abs((mu-corrected)/u-1)<1.e-12
                    for i in range(k,k+6):
                        root=a[1]*x*r**i
                        t=root+fsum(div[j]*(root*y/u)**j for j in range(2,L+1))
                        assert abs(t/ts[i]-1)<1.e-12
                    tests+=1
    print("Geometric lists with restored coefficients and derivatives",tests)


if __name__=="__main__":
    transition()
    restore()
