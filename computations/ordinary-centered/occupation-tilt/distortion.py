"""Exact finite checks for the alternative test using the classical atom."""
from fractions import Fraction as Q
from itertools import product
from math import comb

def stats(s, x, y, d):
    # Differentiate the generating function in the indicated logarithmic
    # direction. The second list records logarithmic derivatives.
    n = len(x)
    H, J = [1]+[0]*s, [0]*(s+1)
    for i,v in enumerate(x+y):
        for j in (range(1,s+1) if i<n else range(s,0,-1)):
            J[j] += v*(J[j-1]+d[i]*H[j-1])
            H[j] += v*H[j-1]
    return H, [Q(a,b) if b else None for a,b in zip(J,H)]

def means(s, x, y):
    H = stats(s,x,y,[0]*len(x+y))[0]
    a = [Q(sum(H[s-i]*v**i for i in range(1,s+1)),H[s]) for v in x]
    b = []
    for j,v in enumerate(y):
        B = stats(s,x,y[:j]+y[j+1:],[0]*(len(x+y)-1))[0]
        b.append(Q(v*B[s-1],H[s]))
    assert sum(a+b) == s
    return a,b

def samples():
    for x,y,s in product(((1,), (4,3), (3,3,1), (4,4,3,1), (2,)*6),
                         ((), (1,), (4,3), (12,8,4,1), (10**15,)*6+(2,1)),
                         range(2,13)):
        if len(x)==1 and s>len(y):
            continue
        mu,pi=means(s,x,y)
        if Q(1,2)<=mu[0]<=Q(51,50):
            yield s,x,y,mu,pi

def deletion():
    laws = cases = p_one = 0
    for s,x,y,_,_ in samples():
        n = len(x)
        m = n+len(y)
        laws += 1
        for d in [tuple(int(j==i) for j in range(m)) for i in range(m)]+[tuple(range(m))]:
            H,J = stats(s,x,y,d)
            psi = J[s]-J[s-1]
            assert min(d) <= psi <= max(d)
            for j,v in enumerate(y):
                tmp = y[:j]+y[j+1:]
                d1 = d[:n+j]+d[n+j+1:]
                B,K = stats(s,x,tmp,d1)
                psiB,psiB0 = K[s]-K[s-1], K[s-1]-K[s-2]
                vs = Q(v*B[s-1],H[s])
                vs0 = Q(v*B[s-2],H[s-1])
                assert 0 <= vs0 <= vs <= 1
                assert psi == (1-vs)*psiB+vs0*psiB0+(vs-vs0)*d[n+j]
                p,q = Q(x[0]*B[s-1],B[s]),Q(x[0]*B[s-2],B[s-1])
                assert 0 <= q <= p and p >= Q(x[0]*H[s-1],H[s]) >= Q(1,3)
                if p==1:
                    assert psiB == d[0]
                    p_one += 1
                else:
                    _,K0 = stats(s,x[1:],tmp,d1[1:])
                    psiC = K0[s]-K0[s-1]
                    assert psiB == (p-q)/(1-q)*d[0]+q*(1-p)/(1-q)*psiB0+(1-p)*psiC
                cases += 1
    print('laws, differentiated deletion identities, forced first letters', laws, cases, p_one)

def ratios():
    count = extreme = 0
    for s,x,y,a0,b0 in samples():
        n = len(x)
        m = n+len(y)
        # The multiplier ratio 11/10 divided by 9/10 is below exp(.3).
        for i in range(3*m):
            multipliers = [9+((i+1)*(j+2)+(i//3)*j*j+j)%3 for j in range(m)]
            if max(multipliers)==min(multipliers):
                continue
            z = tuple(t*h for t,h in zip(x+y,multipliers))
            a,b = means(s,z[:n],z[n:])
            if a[0] > Q(1042,1000):
                continue
            mean = [u/v for u,v in zip(a,a0)]
            odds = [u*(1-v)/(v*(1-u)) for u,v in zip(b,b0)]
            R = max(max(t,1/t) for t in mean+odds)
            assert Q(max(multipliers),min(multipliers)) <= R**36
            count += 1
            extreme += int(any(1-q < Q(1,10**10) for q in b0))
    print('finite displacement comparisons, near-full odd letters', count, extreme)

def inverse():
    solutions = beyond_proxy = 0
    for s,pi,sign,h in product((12,20,32,64,128),
                               (Q(1,5), Q(1,2), Q(4,5), 1-Q(1,10**25)),
                               (1,-1), (Q(0),Q(1,3),Q(1,2),Q(1))):
        N0,N1 = comb(2*s-1,s), comb(2*s-2,s-1)
        p0,p1 = (1-pi)/N0,pi/N1
        b = int(1/(256*s*max(p0,p1)))
        c = b*max(p0,p1)
        u0,u1 = b*p0/(1+h*sign*b*p0),b*p1/(1-h*sign*b*p1)
        assert 0 < b and c <= Q(1,256*s)
        assert max(u0,u1) < 2*c
        R = u1*p0/(u0*p1)
        assert max(R,1/R)-1 <= 145*c
        Z = u0*N0+u1*N1
        for w in (u0/(Z*p0),u1/(Z*p1)):
            assert max(w,1/w) < Q(9,5)
        proxy = min(C*max(pi,t)*t**(s-1)
                    for C,t in ((32,Q(2,5)),(512,Q(13,50))))
        beyond_proxy += int(b*proxy>Q(1,128))
        solutions += 1
    print('occupation solutions, outside both product tests', solutions, beyond_proxy)

if __name__ == '__main__':
    deletion()
    ratios()
    inverse()
