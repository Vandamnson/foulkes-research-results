"""Integral rectangle rounding and the exact site, row and core totals."""
from fractions import Fraction as Q
from math import comb, lcm
from random import Random

rng = Random(46410)


def dominant(x):
    assert all(a>=b for a,b in zip(x,x[1:]+[0]))


def split(f,mu,t,terms):
    # terms are (coefficient, core size, contributions to other degrees).
    z = [mu[f-j-1]-mu[f-j] for j in range(1,t+1)]
    C = sum(c*q for c,q,_ in terms)
    numer = [(f-j)*d for j,d in enumerate(z,1)]
    assert C>sum(numer)
    numer = [C-sum(numer)]+numer
    w = lcm(*range(f-t,f+1))
    exact = [Q(0)]*f
    core = [0]*f
    out = [0]*len(terms[0][2])
    for c,q,data in terms:
        for j,x in enumerate(numer):
            real = Q(c*x,C)
            count = int(real//w)*w
            assert 0<=real-count<w and count*q%(f-j)==0
            for i in range(f-j):
                exact[i] += real*q/(f-j)
                core[i] += count*q//(f-j)
            for i,y in enumerate(data):
                out[i] += count*y
    assert sum(exact)==C
    assert len(set(a-b for a,b in zip(mu,exact)))==1
    left = [x-y for x,y in zip(mu,core)]
    dominant(core)
    dominant(left)
    assert left[0]-left[-1]<=w*sum(q for _,q,_ in terms)*(t+1)
    return sum(left),out


def interior(f,k,odd):
    t,m = 10,rng.randrange(2)
    s = f-t+m
    i0,i1 = (1,3) if odd else (2,0)
    u = k*f**34
    v = u//f**3
    z = u//f**6
    terms = []
    sizes = list(range(odd,k+1,2))
    for i in sizes:
        # Complete subset orbit and the initial subset, both dominant.
        n = comb(k,i)
        for N,rho in ((n,[i*n//k]*k),(1,[1]*i+[0]*(k-i))):
            c = rng.randrange(1,8)*u*f**4+rng.randrange(5000)
            terms.append((c,s*N+sum(rho),[N]+rho))
    b = sum(c*d[0] for c,q,d in terms)+u+v
    if (b+m)%2 != odd:
        c,q,d = terms[-1]
        terms[-1] = (c+1,q,d)
        b += 1
    gamma = [sum(c*d[j+1] for c,q,d in terms)+(i0*u+i1*v)//k
             for j in range(k)]
    p = b+m
    delta = f*p-s*b-sum(gamma)
    assert 0<delta<t*p
    a0,x = divmod(delta,t)
    mu = [p]*(f-t)+[p-a0]*(t-x)+[p-a0-1]*x
    left,(nB,*rho) = split(f,mu,t,terms)
    dominant([x-y for x,y in zip(gamma,rho)])
    n0 = rng.randint(1,12)
    x0 = i0*n0
    n = b-n0-nB
    R = sum(gamma)-x0-sum(rho)
    assert (R-i0*n)%(i1-i0)==0
    n1 = (R-i0*n)//(i1-i0)
    n2 = n-n1
    assert abs(n1-v)+abs(n2-u)<v//100
    for i in sizes:
        d = (i-i0)//(i1-i0)
        n1 -= z*d
        n2 -= z*(1-d)
    assert n1>0 and n2>0 and n1+n2+z*len(sizes)==n
    assert n1*i1+n2*i0+z*sum(sizes)==R
    small = s*n0+x0+(s+i1)*n1+sum(z*(s+i) for i in sizes)
    assert small+(s+i0)*n2==left
    assert (small+(s+i0)*n2+f*mu[0]-left)%f==0
    assert (x0+i1*n1+i0*n2+z*sum(sizes)-sum(gamma)+sum(rho))%k==0


def matrices(f,ranks):
    t = 4
    u = f**30
    z = u//f**6
    deg = [f-3,f-1][:len(ranks)]
    terms = []
    labels = []
    for i,r in enumerate(ranks):
        x = [u]*r
        for h in range(1,r+1):
            c = u*f*rng.randint(1,5)+rng.randrange(100)
            vec = [0]*sum(ranks)
            for j in range(h):
                x[j] += c
                vec[sum(ranks[:i])+j] = 1
            terms.append((c,deg[i]*h,vec))
        labels.append(x)
    x0 = [rng.randint(1,9) for r in ranks]
    e0 = f*sum(x0)
    total = e0+sum(q*(sum(x)-e) for q,x,e in zip(deg,labels,x0))
    gaps = [u*j for j in range(1,t+1)]
    gaps[0] += (-total+sum((f-j)*x for j,x in enumerate(gaps,1)))%f
    base = (total-sum((f-j)*x for j,x in enumerate(gaps,1)))//f
    mu = [base+sum(x for j,x in enumerate(gaps,1) if i<f-j) for i in range(f)]
    assert sum(mu)==total
    left,rounded = split(f,mu,t,terms)
    small = e0
    lengths = []
    for i,(r,q,x,e) in enumerate(zip(ranks,deg,labels,x0)):
        rho,rounded = rounded[:r],rounded[r:]
        rem = [a-b for a,b in zip(x,rho)]
        dominant(rem)
        n = sum(rem)-e
        free = z+((n-z)%f if i else 0)
        lengths.append(n-free)
        assert 0 < n-free and (e+free+n-free-sum(rem))%r==0
        small += q*free
    assert len(lengths)==1 or lengths[1]%f==0
    assert left==small+sum(q*n for q,n in zip(deg,lengths))
    assert (small+deg[0]*lengths[0]-left)%f==0


if __name__ == "__main__":
    count = 0
    for f in (12,13,17,24,29,43,73):
        for k in range(3,9):
            for odd in (0,1):
                interior(f,k,odd)
                count += 1
        for ranks in ([1],[4],[1,1],[1,4],[2,1],[3,5]):
            matrices(f,ranks)
    print("parity completions",count,"matrix completions",7*6)
    print("exact integral rectangles, order, free products and central congruences checked")
