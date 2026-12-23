"""Rational tests of the power sums, Schur coefficient norms and two errors."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from functools import cache
from math import comb,factorial
from characters import parts
from full import chi,classes
assert __debug__


@cache
def H(c,l,x,u):
    X,U = x**l,u**l
    return ((1-U**(c+1))/(1-U)-X**(c+1)*(1-(U/X)**(c+1))/(1-U/X))/(1-X)


def logs(m,c,x,u,z,kind):
    # Keys are (power sum type, degree in y).
    v = [Counter() for _ in range(m+1)]
    for j in range(1,m+1):
        out = v[j]
        if kind!='actual':
            scale = (-1)**(j-1)*H(c-2,j,x,u)/j
            for b in range(1 if kind=='pure' else j+1):
                out[(j,),b] = scale*comb(j,b)*z**(-b)
            continue
        out[(j,),0] -= (1+x**(-j)+u**(-j))/(j*z**j)
        out[(j,),j] += (-1)**j/(j*z**(2*j))
        for l in range(1,j+1):
            if j%l:
                continue
            p = j//l
            for rho,d in classes(p):
                typ = tuple(l*i for i in rho)
                out[typ,0] += (-1)**(l-1)*z**(l-j)*H(c-1-p,l,x,u)/(l*d)
                out[typ,l] += z**(-j)*H(c-p,l,x,u)/(l*d)
    return v


def series(v):
    a = [Counter({((),0):F(1)})]
    for j in range(1,len(v)):
        out = Counter()
        for i in range(1,j+1):
            for (r,h),b in v[i].items():
                for (s,k),d in a[j-i].items():
                    out[tuple(sorted(r+s,reverse=True)),h+k] += b*d*i/j
        a.append(out)
    return a


def schur(a,pi):
    ans = Counter()
    for (s,j),v in a[sum(pi)].items():
        ans[j] += chi(pi,s)*v
    return ans


def norm(v,w,r,b):
    return sum(abs(p-w[j][key])*b**j*r**key[1]
               for j,row in enumerate(v) for key,p in row.items()) + sum(
               abs(p)*b**j*r**key[1] for j,row in enumerate(w)
               for key,p in row.items() if key not in v[j])


def dist(v,w,r):
    return sum(abs(v[j]-w[j])*r**j for j in set(v)|set(w))


def expbound(t,m):
    return sum(t**i/factorial(i) for i in range(m+1))


def run(m,c,d,x,u,z,r,pure):
    R = series(logs(m,c,x,u,z,'pure'))
    B = F(0)
    # Actual one-box norm before iteration with branching.
    for i in range(1,m+1):
        for pi in parts(i):
            a = schur(R,pi)[0]
            assert a>0
            for j,b in enumerate(pi):
                if j+1<len(pi) and pi[j+1]==b:
                    continue
                theta = pi[:j]+((b-1,) if b>1 else ())+pi[j+1:]
                ratio = schur(R,theta)[0]/a
                B = max(B,ratio*chi(pi,(1,)*i)/chi(theta,(1,)*(i-1)))
    if not pure:
        assert B<=F(2*m)/H(c-2,1,x,u)
    trials = 0
    max_error = max_change = max_wrong = F(0)
    for sx,su,sz in product((1,-1),repeat=3):
        X,U,Z = sx*x,su*u,sz*z
        v = logs(m,c,X,U,Z,'actual')
        w = logs(m,c+d,X,U,Z,'actual')
        ref = logs(m,c,X,U,Z,'pure' if pure else 'both')
        E = expbound(norm(v,ref,r,B),m)
        delta = expbound(norm(w,v,r,B),m)-1
        old,new,model = map(series,(v,w,ref))
        S = series(logs(m,c,X,U,Z,'pure'))
        for pi in parts(m):
            base = schur(R,pi)[0]
            main = schur(S,pi)[0]
            ref1 = schur(model,pi)
            expected = Counter({j:main*comb(m,j)*Z**(-j) for j in range(m+1)})
            assert not dist(ref1,Counter({0:main}) if pure else expected,r)
            f0,f1 = schur(old,pi),schur(new,pi)
            scale = base*(1+r/z)**m
            assert dist(f0,ref1,r)<=scale*(E-1)
            assert dist(f1,f0,r)<=scale*E*delta
            max_error = max(max_error,dist(f0,expected,r)/scale)
            max_wrong = max(max_wrong,dist(f0,Counter({0:main}),r)/scale)
            max_change = max(max_change,dist(f1,f0,r)/scale)
            trials += 1
    assert 0<max_change<max_error
    print(c,d,trials,'pure' if pure else 'both',*(f'{float(v):.6g}' for v in
          (B,max_error,max_change,max_wrong)))
    return max_error,max_change


if __name__=='__main__':
    print('cap step tests model corner-weight relative-error relative-change omit-multiset')
    changes = []
    for cap in (32,48,80):
        changes.append(run(4,cap,2,F(7,8),F(3,4),F(2),F(3,4),False)[1])
    assert changes[0]>changes[1]>changes[2]
    for j in (4,8,12):
        run(4,80,1,F(1,2),F(1,2**j),F(2**(4*j)),F(1),True)
