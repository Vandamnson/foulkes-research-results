"""Finite precision tests for the infinite lists, the cutoff, and both sign tests."""
from math import exp, expm1, log, log1p, fsum

# C_l for a geometric list d r^i, i=0,1,... .
# Use summation in opposite orders before and after separating k rows.
n=220
def pressure(d,r,dust):
    return [0.]+[exp((dust if l==1 else 0.)-
                     fsum(log1p(-(d*r**i)**l) for i in range(n)))
                 for l in range(1,n+1)]


def kernel(w,L):
    return L if w==0 else -expm1(-w*L)/w


def radii(c,w,L,N):
    coeff=[c[l]*kernel(l*w,L) for l in range(n+1)]
    lo,hi=0.,1.
    for _ in range(70):
        z=(lo+hi)/2
        val=fsum(coeff[l]*z**l for l in range(1,n+1))
        if val<N:
            lo=z
        else:
            hi=z
    mass=[coeff[l]*z**l for l in range(n+1)]
    assert z<.86 and abs(sum(mass)-N)<1e-12
    U=fsum(mass[l]/l for l in range(1,n+1))-N*log(z)
    return z,mass,U


def tail(d,r,k,l):
    return (d*r**k)**l/(1-r**l)


def cuts(d,r,dust,w,R):
    c=pressure(d,r,dust)
    z,mass,U=radii(c,w,1.,R)
    A=mass[1]
    D=A*dust
    T=[fsum(mass[l]*x**l/(1-x**l) for l in range(1,n+1))
       for x in (d*r**i for i in range(n))]
    div=[0.]*(n+1)
    for l in range(1,n+1):
        for j in range(l,n+1,l):
            div[j]+=mass[l]
    worst=0.
    for k in (0,1,3,9,17):
        kept=[d*r**i for i in range(k)]
        y=dust+tail(d,r,k,1)
        u=A*y
        mu=fsum(T[k:])+D
        # Compare the restored coefficients in (22) to (3).
        for l in range(1,28):
            rhs=exp((dust if l==1 else 0.)+
                fsum(tail(d,r,k,l*j)/j for j in range(1,n+1))-
                fsum(log1p(-x**l) for x in kept))
            worst=max(worst,abs(c[l]-rhs)/c[l])
        # Test the individual equations for the marked roots and the two
        # scalar derivatives, including the real integration variable.
        for i in range(k,k+10):
            x=d*r**i
            v=A*x
            t=v+fsum((v*y/u)**j*div[j] for j in range(2,n+1))
            worst=max(worst,abs(t-T[i])/T[i])
        extra=fsum(tail(d,r,k,j)*div[j] for j in range(2,n+1))
        worst=max(worst,abs(u+extra-mu)/mu,abs(mu-extra-u)/u)
        # Compare the log amplitude from all marked powers to the
        # elementary product. Sum after scaling to avoid large inverses.
        for X in [1.,1.]+kept:
            actual=-y/X-fsum((d*r**k/X)**j/(1-r**j)/j for j in range(2,n+1))
            wanted=-dust/X+fsum(log1p(-d*r**i/X) for i in range(k,n))
            worst=max(worst,abs(actual-wanted)/(1+abs(wanted)))
    assert worst<3e-13
    print("w %.2f  R %.2f  dust %.2f  five cutoffs agree to 3e-13"%(w,R,dust))


def signs():
    seq=((0.,0.,0.),(0.,0.,.7),(.21,.52,0.),(.13,.64,.42))
    equal=strict=0
    for w in (0.,.7,1.):
        for d,r,dust in seq:
            c=pressure(d,r,dust)
            z,_,_=radii(c,w,1.,1.)
            sign=log(z)+fsum(c[l]*(z*exp(-w))**l/l for l in range(1,n+1))
            gaps=[-sign]
            for R in (1.1,1.5):
                zt,_,ut=radii(c,w,1.,R)
                zs,_,us=radii(c,w,R,1.)
                gaps.extend([ut-us,zt-zs*kernel(w,R)/kernel(w,1.)])
            if d+dust==0.:
                assert max(map(abs,gaps))<1.e-12
                equal+=len(gaps)
            else:
                assert min(gaps)>1.e-7
                strict+=len(gaps)
    print("Unit-only equalities and strict inequalities",equal,strict)


def example():
    print("Equal leading rows, dust of total mass C, gap one")
    print("C   d0    z    limiting S/T")
    for C in (.25,1.,2.,4.):
        lo,hi=0.,C+1.
        for _ in range(66):
            d0=(lo+hi)*.5
            # z/(1-z) + z*(exp(d0)-1) = 1
            h=expm1(d0)
            z=2/(2+h+(h*h+4)**.5)
            if z*exp(d0)*d0<C:
                lo=d0
            else:
                hi=d0
        ratio=z*exp(z*h)/(1-z)
        assert abs(z*exp(d0)*d0-C)<1.e-12 and 0<ratio<1.
        print("%g %.9f %.9f %.9f"%(C,d0,z,ratio))


if __name__=="__main__":
    for R in (1.,1.5):
        for w in (0.,.7,1.):
            cuts(.24,.57,0.,w,R)
            cuts(.16,.67,.28,w,R)
    signs()
    example()
