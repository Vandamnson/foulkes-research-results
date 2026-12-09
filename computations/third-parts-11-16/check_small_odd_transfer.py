"""Exact certificate for all 2 <= r < 30 in small-odd-transfer.txt."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, factorial, lcm
import sympy as S

x = S.symbols('x')


def times(a, v, u):
    """Ascending coefficients after multiplication by v+u*x."""
    b = [0]*(len(a)+1)
    for i, c in enumerate(a):
        b[i] += v*c
        b[i+1] += u*c
    return b


@cache
def partial(k):
    """Entry d-1, residue e is the ascending polynomial for that wave."""
    Q = S.Poly(1, x, domain=S.QQ)
    for i in range(2, k+1):
        Q *= S.Poly(1-x**i, x, domain=S.QQ)
    A = []
    for d in range(1, k+1):
        h = k//d-(d == 1)
        H = S.Poly(S.cyclotomic_poly(d, x), x, domain=S.QQ)**h
        cofactor = Q.exquo(H).rem(H)
        R = cofactor.invert(H)
        assert R.degree() < H.degree() and (R*cofactor).rem(H).is_one
        V = R*(S.Poly(1-x**d, x, domain=S.QQ)**h).exquo(H)
        vals = [F(c) for c in reversed(V.all_coeffs())]
        assert len(vals) <= d*h
        B = []
        for e in range(d):
            z = [0]*h
            for j in range(e, len(vals), d):
                u = [vals[j]]
                for l in range(1, h):
                    u = times(u, l*d-j, 1)
                z = [a+b for a, b in zip(u, z)]
            B.append([F(a, d**(h-1)*factorial(h-1)) for a in z])
        A.append(B)
    return A


def lower_polynomial(k):
    """Return Z(q,v), using exact pole 1 and absolute bounds elsewhere."""
    Z = defaultdict(F)
    T = (k+2)//2
    for r, orient in [(k, 1), (k-1, -1)]:
        W = partial(r)
        L = W[0][0]
        sums = [{0: 1}]+[defaultdict(int) for _ in range(r)]
        for i in range(r):
            for s in reversed(range(i+1)):
                for j, c in sums[s].items():
                    sums[s+1][j+i] += c
        for s in range((r-1)//2+1):
            assert sum(sums[s].values()) == comb(r, s)
            a = r-2*s-(orient == 1)
            b = a+orient
            c0 = b*T-2*s+(-r*(r-1)//2 if orient == 1 else (3*r-r*r+2)//2)
            mom = [sum(c*(c0+j)**t for j, c in sums[s].items()) for t in range(len(L))]
            for t in range(len(L)):
                c = orient*(-1)**s*sum(L[h]*comb(h,t)*mom[h-t] for h in range(t,len(L)))
                for i in range(t+1):
                    Z[i,t-i] += c*comb(t,i)*a**i*b**(t-i)
        for d in range(2, r+1):
            B = W[d-1]
            for t in range(len(B[0])):
                c = max(abs(b[t]) for b in B)*r**t*2**(r-1)
                for j in range(t+1):
                    for i in range(j+1):
                        Z[i,j-i] -= c*comb(t,j)*(T+1)**(t-j)*comb(j,i)
    return Z


def shifted_check(Z, offset, swap):
    """Prove Z(q+offset,v)>=0, or Z(q,v+offset)>=0 when swap=True."""
    out = defaultdict(int)
    D = lcm(*(a.denominator for a in Z.values()))
    for (i,j), a in Z.items():
        if swap:
            i,j = j,i
        b = int(a*D)
        assert b == a*D
        for u in range(i+1):
            out[u,j] += b*comb(i,u)*offset**(i-u)
    assert all(c>=0 for c in out.values())


def value(k, q, v, rows):
    """Direct paired difference, with 'rows' the two ordinary Gaussian arrays."""
    p = q+v+(k+2)//2
    m = 2*p+2
    a, b = 2*q+1+k, 2*p-k-2*q
    assert m>=2*k+2 and 1<=a<m and 1<=b<m
    def mu(r, l):
        row = rows[r]
        t, rem = divmod(r*(m-r)+1-l, 2)
        assert not rem and t>0 and len(row)==r*(m-r)+1
        return row[t]-row[t-1]
    return mu(k,a)-mu(k-1,b)


@cache
def small_row(m,k):
    p = [1]+[0]*(k*(m-k))
    for i in range(1,k+1):
        for j in range(len(p)-1,m-k+i-1,-1):
            p[j] -= p[j-m+k-i]
        for j in range(i,len(p)):
            p[j] += p[j-i]
    assert sum(p)==comb(m,k)
    return p


def small_residues(k):
    h = lcm(*range(2,k+1))
    cases = 0
    def direct(q,v):
        m = 2*(q+v+(k+2)//2)+2
        return value(k,q,v,{r:small_row(m,r) for r in [k,k-1]})
    for i,j in product(range(h),repeat=2):
        for a,b in ([(i,j)] if i+j else [(h,0),(0,h)]):
            for r in range(k-1):
                for t in range(k-1-r):
                    u = sum(comb(r,x)*comb(t,y)*(-1)**(r+t-x-y)*direct(a+x*h,b+y*h)
                            for x in range(r+1) for y in range(t+1))
                    assert u>=0,(k,a,b,r,t,u)
                    cases += 1
    print('k',k,'nonnegative binomial coefficients',cases,flush=True)


def bounded(k,Q,V):
    """Check the leftover box by integer Pascal recurrence."""
    T = (k+2)//2
    rows = [[1]]
    count = 0
    for m in range(1,2*(Q+V-2+T)+3):
        if m<=k:
            rows.append([1])
        for r in range(min(m-1,k),0,-1):
            z = rows[r]+[0]*r
            for j,c in enumerate(rows[r-1],m-r):
                z[j] += c
            rows[r] = z
        if m%2 or m<2*k+2:
            continue
        u = (m-2)//2-T
        for q in range(max(0,u-V+1),min(Q,u+1)):
            v = u-q
            assert value(k,q,v,rows)>=0,(k,q,v)
            count += 1
    assert count==sum(q+v+T>=k for q in range(Q) for v in range(V))
    print('k',k,'orthants',Q,V,'bounded comparisons',count,flush=True)


def run():
    for k in [3,4]:
        small_residues(k)
    for k in range(5,31):
        Q = 20 if k<=8 else 100
        V = {5:320,6:640,8:160}.get(k,100)
        Z = lower_polynomial(k)
        shifted_check(Z,Q,False)
        shifted_check(Z,V,True)
        bounded(k,Q,V)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    run()
