"""Independent quadrature of the censored normal and finite tilted steps."""
from functools import cache
from pathlib import Path
import sys
from math import exp, sqrt, log, pi
from scipy.integrate import quad
from scipy.optimize import brentq

base = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'balanced-flags'))
from check import pts, dim, info, branch
assert __debug__


@cache
def tilt(u):
    def moment(t,k):
        # Scale for tiny u, where the mass lies in a narrow layer near zero.
        g = min(u,1.)
        return g*quad(lambda x: x**k*exp(t*g*x-(g*x)**2/2),
                      -max(48.,12./(g+g*t)),u/g,epsabs=1.e-13,
                      epsrel=1.e-13)[0]*g**k/sqrt(2*pi)
    t = brentq(lambda t:moment(t,1),0.,1./u,xtol=1.e-14)
    Z=moment(t,0)
    assert abs(t*Z-exp(t*u-u*u/2)/sqrt(2*pi)) < 5.e-12
    assert abs(moment(t,2)/Z-(1-u*t)) < 5.e-11
    return log(Z),t


def main():
    values = [0.025,0.05,0.1,0.25,0.5,1.,1.25,1.5,2.,2.5,3.,4.,5.,6.]
    for u in values:
        f,t = tilt(u)
        assert 0<t<1/u
        h=u*1.e-5
        f0,t0=tilt(u-h)
        f1,t1=tilt(u+h)
        assert abs((f1-f0)/(2*h)-t)<1.e-7
        assert abs((t1-t0)/(2*h)*(1-u*t)+u*t)<1.e-7
        assert all(tilt(v)[0] <= f+t*(v-u)+1.e-12 for v in values)
    print('Truncated Gaussian moment, derivatives and tangents:',len(values),'cutoffs')

    tests = edges = 0
    for r in range(3,7):
        for size in range(1,12):
            for x in pts(size,size,r):
                xi,_,_,var=info(x)
                if not var:
                    continue
                sigma=sqrt(var)
                a=int(xi)+1
                u=float(a-xi)/sigma
                f,t=tilt(u)
                t0=.25/sigma
                forward=reverse=0.
                for y in branch(x):
                    d=size-sum(y)
                    Y=float(d-xi)/sigma
                    if d<=a and u+Y/(r-1)>.02:
                        v=float(a-info(y)[0])/sigma
                        assert abs(v-u-Y/(r-1)) < 1.e-12
                        assert (r-1)*tilt(v)[0]-r*f <= -f+t*Y+1.e-10
                        edges+=1
                    # Two-coordinate exchange in the presence of a cutoff.
                    for z in branch(y):
                        e=sum(y)-sum(z)
                        w=dim(z)/dim(x)
                        if d<=a:
                            forward+=w*exp(t*Y+t0*float(e-xi))
                        if e<=a:
                            reverse+=w*exp(t*float(e-xi)/sigma+t0*float(d-xi))
                assert abs(forward-reverse) < 1.e-11
                tests+=1
    print('Tilted coordinate exchanges:',tests,'rows,',edges,'potential increments')


if __name__=='__main__':
    main()

