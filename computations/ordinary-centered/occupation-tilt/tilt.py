"""Exact finite checks for the mixed occupation tilt. Standard library only."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb, prod

def independent(s, x, y, H, pm, mu, pi, target, odds):
    # Conditional geometric and Bernoulli law at a mode of the total.
    assert H[s]**2 >= H[s-1]*H[s+1]
    assert all(H[i]**2 >= H[i-1]*H[i+1] for i in range(1, s+1))
    xi = H[s-1]/H[s]
    assert Q(328, 1000) <= xi < 1
    e = [xi*v for v in x]
    lmb = [xi*v/(1+xi*v) for v in y]
    m = Q(1042, 1000)
    cmp = Q(101, 99)
    assert all(a/(1+a) <= t <= a and a <= v*mu[0]
               for a, t, v in zip(mu, e, x))
    assert all(xi*a <= t <= a and a/(1+a) <= t and xi*(1-t) <= 1-a
               for a, t in zip(pi, lmb))
    assert all(0 < a <= cmp*b and b <= cmp*a
               for a, b in zip(mu+pi, target+odds))
    assert all(0 < a < 1 and a*(1-b) <= cmp*b*(1-a)
               for a, b in zip(pi, odds))
    assert Q(1, 2) <= target[0] <= Q(51, 50) and mu[0] <= m
    assert sum(mu+pi) == s == sum(target+odds)
    eta = min([Q(1), target[-1]]+odds)
    d = 1-odds[0] if odds else Q(1)
    assert x[-1] >= eta/2
    assert all(Q(97, 100)*eta <= v <= 4/d for v in y)
    l = min(s, sum(v>1 for v in y))
    r = s-l
    D = sum((1-v for v in pi[:l]), Q(0))
    T = r+D
    assert T == sum(mu+pi[l:])
    mass = prod(1-a for a in e+lmb)*xi**s*H[s]
    var = sum(t/(1-t)**2 for t in e)+sum(t*(1-t) for t in lmb)
    assert mass > 0 and max(0, 3/mass-4)**2 <= 256*var
    assert pm*mass == prod(1-a for a in e+lmb[l:])*xi**r*prod(lmb[:l])
    checks = 0
    if r:
        tails = [H[s-i]/H[s] for i in range(s+1)]+[Q(0)]
        assert sum(tails[1:]) == mu[0]
        for i in range(s+1):
            assert (T+xi*i)*tails[i+1] >= xi*(T-i)*tails[i]
            checks += 1
        rho = mu[0]/(1+mu[0])
        assert T*(xi-rho) <= xi*rho*(1+2*mu[0])
        assert xi**r <= 9*rho**r
    def proxy(floor):
        return prod(max(floor, u) for u in (odds+[Q(0)]*s)[:s])
    b1, b2 = 32*proxy(Q(2, 5)), 512*proxy(Q(13, 50))
    assert pm <= min(b1, b2)
    return min(b1, b2), checks

def enumerated():
    # Direct enumeration at a prescribed activity. The target means are
    # induced by the occupations. The proof of the peak estimates uses
    # only the activity cap, not the sufficient test on the proxy.
    def monomials(s, n, k):
        for beta in product((0,1), repeat=k):
            if sum(beta) > s:
                continue
            for inds in combinations_with_replacement(range(n), s-sum(beta)):
                yield tuple(inds.count(i) for i in range(n))+beta

    totals = [0,0,0,0]
    xs = ((1,), (1,1), (5,3), (4,2,1), (5,4,3,1))
    ys = ((), (1,), (3,2), (4,4,1), (21,6,3,1), (5000,4999,2,1))
    for xx, yy in product(xs, ys):
        n,k = len(xx),len(yy)
        x,y = [Q(v,xx[0]) for v in xx], [Q(v,xx[0]) for v in yy]
        if n+k == 1:
            continue
        def atoms(j):
            return [(w, prod(v**a for v,a in zip(x+y,w)))
                    for w in monomials(j,n,k)]
        H = [sum(u for w,u in atoms(i)) for i in range(9)]
        for s in range(1,8):
            if n == 1 and s > k:
                continue
            sites = atoms(s)
            highest = max(v for w,v in sites)
            pm = highest/H[s]
            def means(law):
                return [sum(p*w[i] for w,p in law) for i in range(n+k)]
            mu = means([(w,v/H[s]) for w,v in sites])
            for sign, power in product((1,-1), (0,1)):
                z,h = 2/highest, Q(power,200)
                c = [(w,z*v/(1-h*sign*(-1)**sum(w[n:])*z*v)) for w,v in sites]
                b = sum(f for w,f in c)
                target = means([(w,t/b) for w,t in c])
                if not Q(1,2) <= target[0] <= Q(51,50):
                    continue
                _,checks = independent(s,x,y,H,pm,mu[:n],mu[n:],target[:n],target[n:])
                totals[0] += 1
                totals[1] += checks
                totals[2] += int(power != 0)
                totals[3] += int(not k)
    print('enumerated laws, tail recurrences, corrected laws, even only', *totals)

def paths():
    # One odd letter, n=s interchangeable even letters. Invert (T1)
    # separately on the two odd-occupancy classes at fixed target means.
    count = margin = near = 0
    for s in (20, 24, 32, 60, 100):
        b = 2**s
        n = s
        size0 = comb(n+s-1,s)
        size1 = comb(n+s-2,s-1)
        for sign, h, pi in product((1,-1), (Q(0),Q(1,3),Q(1,2),Q(1)),
                                   (Q(1,10), Q(1,2), Q(9,10), 1-Q(1,10**30))):
            c0,c1 = b*(1-pi)/size0,b*pi/size1
            z = c0/(1+h*sign*c0)
            u = c1/(1-h*sign*c1)
            y = u/z
            assert z/(1-h*sign*z)*size0 == b*(1-pi)
            assert u/(1+h*sign*u)*size1 == b*pi
            assert max(z,u) < Q(1,100)
            H = [Q(1)]+[comb(n+j-1,j)+y*comb(n+j-2,j-1) for j in range(1,s+2)]
            r = y*size1/H[s]
            pm = max(Q(1),y)/H[s]
            cap,_ = independent(s,[Q(1)]*n,[y],H,pm,[(s-r)/n]*n,[r],[(s-pi)/n]*n,[pi])
            assert b*cap <= Q(1,128)
            assert Q(99,100)*b <= z*H[s] <= Q(101,100)*b
            old = 32*max(pi,Q(51,100))*Q(51,100)**(s-1)
            count += 1
            margin += int(old*b*b > Q(1,10**4))
            near += int(1-pi < Q(1,10**20))
    print('exact tilt solutions, outside earlier sparse test, near-full odd letter', count, margin, near)

if __name__ == '__main__':
    enumerated()
    paths()
