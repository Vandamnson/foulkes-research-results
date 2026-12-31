"""Checks of the tilted mixed-character estimates in Proof.md."""
from fractions import Fraction as Q
from itertools import product
from math import prod,comb


def char(s,x,y):
    f=[1]+[0]*s
    for u in x:
        for i in range(1,s+1): f[i]+=u*f[i-1]
    for u in y:
        for i in range(s,0,-1): f[i]+=u*f[i-1]
    assert all(f[i]**2>=f[i-1]*f[i+1] for i in range(1,s))
    return f


def stats(s,x,y):
    f=char(s,x,y)
    H=f[s]
    mu=[Q(sum(f[s-i]*u**i for i in range(1,s+1)),H) for u in x]
    nu=[Q(u*char(s-1,x,y[:j]+y[j+1:])[-1],H) for j,u in enumerate(y)]
    assert sum(mu)+sum(nu)==s
    return H,mu,nu


def tilt():
    tests=negative=0
    largest=Q(0)
    xsets=((4,4,2,1),(4,3,3,2,1,1),(3,3,3,3,3,3),(5,2,1),(3,2))
    ysets=((),(4,2),(12,5,5),(28,25,23,9),(23,12,7,7,5,3),(4,)*8,
           (1000,)*7+(5,),(5000,)*8+(100,10,1))
    for s,x,y in product(range(2,13),xsets,ysets):
        H,mu,nu=stats(s,x,y)
        if not Q(1,2)<=mu[0]<=Q(51,50): continue
        eta=min(mu[-1],nu[-1] if nu else 1,1)
        d=1-(nu[0] if nu else 0)
        assert x[-1]>=x[0]*eta/2
        assert all(x[0]*eta<=v<=3*x[0]/d for v in y)
        k=min(s,sum(t>x[0] for t in y))
        pmax=Q(prod(y[:k])*x[0]**(s-k),H)
        bound=prod(max(Q(51,100),t) for t in (nu+[0]*s)[:s])
        assert pmax<=32*bound
        largest=max(largest,pmax/bound)
        p1=Q(x[0]*char(s-1,x[1:],y)[-1],H)
        assert p1<=Q(9,10) or pmax>Q(1,5)
        for i in range(1,min(s,len(y))+1):
            prob=Q(prod(y[:i])*char(s-i,x,y[i:])[-1],H)
            assert prob<=prod(nu[:i])
            # Conditioned tail of the first even coordinate after forcing i odds.
            for h in range(1,s-i+1):
                lhs=Q(prod(y[:i])*x[0]**h*char(s-i-h,x,y[i:])[-1],H)
                rhs=prob*Q(x[0]**h*char(s-h,x,y)[-1],H)
                assert lhs<=rhs
                negative+=1
        tests+=1
    print("tilted laws",tests,"conditioned tails",negative,"relative atom upper hundredths",-((-100*largest.numerator)//largest.denominator))


def diagonal(n):
    # Real orthogonal matrices. Each record is a pair of diagonal entries,
    # determinant and whether all eigenvalues are equal.
    yield (1,1,1,1)
    yield (-1,-1,1,-1)
    if n==2:
        for t in (0,Q(3,5),-Q(5,13),Q(99,101),-1,1):
            yield (t,-t,-1,0)


def gaps():
    tests=0
    near=Q(1)
    for s,x,y in product((2,3,4),((4,1),(4,2),(5,4),(3,3)),
                         ((8,7),(13,8),(20,7),(100,100),(4,1),(3,3))):
        H,mu,nu=stats(s,x,y)
        if not Q(1,2)<=mu[0]<=Q(51,50): continue
        eta=min(1,mu[-1],nu[-1])
        d=1-nu[0]
        for L,M in product(diagonal(2),diagonal(2)):
            if L[3]==M[3] and L[3]: continue
            tr=x[0]*L[0]+x[1]*L[1]
            det=x[0]*x[1]*L[2]
            h=[1,tr]
            for i in range(2,s+1): h.append(tr*h[-1]-det*h[-2])
            G=h[s]+(y[0]*M[0]+y[1]*M[1])*h[s-1]+y[0]*y[1]*M[2]*h[s-2]
            f=Q(G,H)
            gap=(1-abs(f))/4
            assert gap>=eta*d/512
            tests+=1
            near=min(near,gap/(eta*d))
    print("two-block tests",tests,"min scaled spectral gap",near)


def haar():
    # At U(2), diagonal entries are exp(i(phi +/- psi)) sqrt(r),
    # determinant exp(2i phi). r uniform in [0,1], phases independent.
    # Expand h_l(A) in trace and determinant for A=diag(x) U.
    tests=0
    for x1,x2 in ((5,2),(2,1),(1,1)):
        for d in range(45):
            for q,t in product(range(d//2+1),repeat=2):
                l=d-2*q
                k=d-2*t
                z=Q(0)
                for j in range(l//2+1):
                    m=l-2*j
                    if m<k: continue
                    r=(m-k)//2
                    weight=x1**(q+j+m-r)*x2**(q+j+r)
                    z+=Q((-1)**j*comb(l-j,j)*comb(m,r)*weight,1+(m+k)//2)
                assert z*(k+1)==int(q==t)*x1**(d-t)*x2**t
                tests+=1
    print("U(2) highest matrix integrals",tests)


def families():
    # Test the examples further into the family without enumerating forms.
    # Use a coarse bound (.51)^100 <= 2^-90 for large u.
    for u in (2**65,2**80,2**120):
        for g,e,old in product((1,u//2,u),range(2),range(2)):
            a=u**10+((g+e)%2)
            b=a if old else a+g
            m=3*u if old else 3*u+g
            C=m*m*(2*b).bit_length()
            assert b//8>=10**18*m*m*C*(C+u*u)**2
            assert Q(51,100)**100<=Q(1,2**90)
            assert 5+14+2*b.bit_length()<90*(2*u//100)
            s=2*u+g
            v=(a-s)//2
            assert Q(v-u*u,b)>=Q(1,4) and Q(v+e,b)<=Q(1,2)
            assert (a+s)*u+2*u*v+u*e==a*2*u
    print("36 parameter and parity checks for growing mixed examples")


if __name__=="__main__":
    tilt()
    gaps()
    haar()
    families()
