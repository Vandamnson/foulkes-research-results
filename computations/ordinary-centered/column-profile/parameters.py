"""Numerical checks of pressure, site parity, omitted columns, the sign and (2)."""
from itertools import product
from math import comb, exp, expm1, fsum, log, log1p, prod

assert __debug__


def phi(U, odd):
    return log1p(U) if odd else -log1p(-U)


def mass(U, odd, w):
    if not w:
        return U/(1+U if odd else 1-U)
    return (phi(U, odd)-phi(U*exp(-w), odd))/w


def bisect(func, lo, hi):
    for _ in range(65):
        mid = (lo+hi)/2
        if mid in (lo, hi):
            break
        if func(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo+hi)/2


def triples(target, w):
    def params(x):
        def vals(z):
            return [comb(3, i)*mass(z*x**i, i % 2, w) for i in range(4)]
        z = bisect(lambda z: sum(vals(z))-1, 0., 1/max(1,x**2))
        a = vals(z)
        return z, fsum(i*y for i, y in enumerate(a))/3

    x = bisect(lambda x: params(x)[1]-target, .01, 1000.)
    z, col = params(x)
    assert abs(col-target) < 1e-10
    return z, x


def integral(f):
    def part(a, b, fa, fb, m, fm, tol, depth):
        l, r = (a+m)/2, (m+b)/2
        fl, fr = f(l), f(r)
        old = (b-a)*(fa+4*fm+fb)/6
        new = (b-a)*(fa+4*fl+2*fm+4*fr+fb)/12
        if abs(new-old) <= tol*15:
            return new+(new-old)/15
        assert depth < 32
        return (part(a,m,fa,fm,l,fl,tol/2,depth+1)
                +part(m,b,fm,fb,r,fr,tol/2,depth+1))
    return part(0., 1., f(0.), f(1.), .5, f(.5), 2e-12, 0)


def examples():
    def values(w):
        z, x = triples(.75, w)
        def integrand(s):
            u = z*exp(-w*s)
            return s*sum(comb(3,i)*mass(u*x**i, i % 2, 0.) for i in range(4))
        v = integral(integrand)
        G = fsum(comb(3,i)*phi(z*exp(-w)*x**i, i % 2) for i in range(4))
        return v, z, x, z*exp(G)

    for target in (.25, .5):
        w = 0. if target == .5 else bisect(lambda t: target-values(t)[0], 0., 12.)
        v, z, x, ratio = values(w)
        assert abs(v-target) < 1e-10 and 0 < ratio < 1 and x > 1
        print("v %.2f  w %.9f  z %.9f  X %.9f  ratio %.9f"%(v,w,z,x,ratio))


def check(c, X, d, w, cut):
    data = []
    for idx in product((0, 1), repeat=len(X)):
        r = prod(x for x, bit in zip(X, idx) if bit)
        data.append((idx, r, (c+sum(idx)) % 2))
    J = -expm1(-w)/w if w else 1.
    def G(u):
        return (fsum(phi(u*r, odd) for _, r, odd in data)
                +u*expm1(d)*prod(1+x for x in X))

    def n(z):
        return (fsum(mass(z*r, odd, w) for _,r,odd in data)
                +z*J*expm1(d)*prod(1+x for x in X))

    hi = min((1/r for _,r,odd in data if not odd), default=100.)
    z = bisect(lambda z: n(z)-1, 0., hi)
    assert abs(n(z)-1) < 1e-10
    A = z*J*exp(d)*prod(1+x for x in X)
    D = d*A
    t = [fsum(mass(z*r, odd, w) for ids,r,odd in data if ids[i])
         +z*J*expm1(d)*prod(1+x for x in X)*u/(1+u) for i,u in enumerate(X)]
    M = sum(t)+D
    gamma = max([0.]+[1-D-sum(1-v if bit else v for bit,v in zip(ids,t))
                      for ids,_,odd in data if odd])
    v = integral(lambda s: s*(fsum(mass(z*exp(-w*s)*r,odd,0.)
                                      for _,r,odd in data)
                              +z*exp(-w*s)*expm1(d)*prod(1+x for x in X)))
    assert gamma*gamma/2 < v <= .500000001 and all(0 < val < 1 for val in t)
    if c == 0:
        ln = log(z)+G(z*exp(-w))
        assert ln < -1e-8 if (d or len(X) >= 2) else abs(ln) < 1e-11

    # Differentiate (13) w.r.t. the remaining powers. For the coefficient
    # of p_j, use a sum over l dividing j. Signs depend on both l and j.
    while cut < len(X) and X[cut]*z*prod(max(1., x) for x in X) > .5:
        cut += 1
    wgt = [0.]*90
    for l in range(1, len(wgt)):
        L = -expm1(-w*l)/(w*l) if w else 1.
        e = (-1)**(l-1)
        wgt[l] = (e**c*z**l*L*prod(1+e*x**l for x in X)
                  *exp(d if l == 1 else 0.))
    assert abs(A-wgt[1]) < 1e-11
    derivatives = [0.]*len(wgt)
    for l in range(1,len(wgt)):
        for j in range(l,len(wgt),l):
            derivatives[j] += (-1)**(j-1)*wgt[l]
    for i in range(cut,len(t)):
        tau = fsum(derivatives[j]*X[i]**j for j in range(1,len(wgt)))
        assert abs(tau-t[i]) < 2e-11, (c, X, d, w, z, i, tau, t[i])
    y = d+sum(X[cut:])
    extra = fsum(derivatives[j]*sum(x**j for x in X[cut:])
                 for j in range(2,len(wgt)))
    assert abs(y*A+extra+sum(t[:cut])-M) < 3e-11
    return gamma > 0, max([z*r for _,r,odd in data if odd]+[0.]) > 1, len(X)-cut


if __name__ == "__main__":
    tests = []
    for c in (0, 1, 2, 3):
        for x in ((), (.15,), (.25, .1), (1.5, .07, .04), (4., .75, .1, .05, .02)):
            for d in (0., .17, .6):
                if not x and d == 0 and c % 2:
                    continue
                for w in (0., 1., 3., 5.):
                    tests.append(check(c,x,d,w,max(0,len(x)-2) if len(x) != 3 else 1))
    print("tests, positive threshold, odd argument above one, omitted coordinates",
          len(tests), sum(t[0] for t in tests), sum(t[1] for t in tests), sum(t[2] for t in tests))
    examples()
