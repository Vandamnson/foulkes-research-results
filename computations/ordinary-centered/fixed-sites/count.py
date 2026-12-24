"""A finite model for summing the fixed-site count near the second angular peak."""
from fractions import Fraction as F
from math import factorial
from collections import Counter
from functools import cache
assert __debug__


def conv(f,g,t):
    return [sum(f[j]*g[i-j] for j in range(i+1)) for i in range(t+1)]


def test(n,d,h):
    # n is the extracted number of sites, d the degree of a first-cycle marker.
    # e^(h z) is split into sum l^d (h z)^l/l! and longer cycles into
    # exp(h sum_{t>=2} z^t/t). We keep l above n for the cancellation test.
    top=2*n
    longer=[F(1)]
    for i in range(1,top+1):
        longer.append(h*sum(longer[:i-1],F(0))/i)
    fixed=[F(l**d*h**l,factorial(l)) for l in range(top+1)]
    left=conv(fixed,longer,top)
    # Alternatively use (z d/dz)^d on exp(h z) before removing the exponential.
    poly=[1]
    for j in range(d):
        prev=poly+[0]
        poly=[i*c+h*(prev[i-1] if i else 0) for i,c in enumerate(prev)]
    complete=[1]
    for j in range(1,top+1):
        complete.append(complete[-1]*(h+j-1)//j)
    assert left==conv(poly+[0]*(top+1-len(poly)),complete,top)
    # Sign at the second peak and the exact second-difference identity.
    rho=F(n,max(n+1,h))
    v=[s*rho**i for i,s in enumerate(fixed)]
    alt=sum((-1)**i*t for i,t in enumerate(v))
    p=[0,0]+v+[0,0]
    dd=[a-2*b+c for a,b,c in zip(p,p[1:],p[2:])]
    assert sum((-1)**i*t for i,t in enumerate(dd))==4*alt
    assert 4*abs(alt)<=sum(map(abs,dd))
    # A model retaining just the length-two terms has no loss at pi.
    even=[F(0) if i%2 else F(h**(i//2),2**(i//2)*factorial(i//2)) for i in range(top+1)]
    assert sum((-1)**j*t*rho**j for j,t in enumerate(even))==sum(t*rho**j for j,t in enumerate(even))
    return abs(alt)/sum(v),sum(map(abs,dd))/sum(v)


if __name__=="__main__":
    tally=Counter()
    for n in (6,12,24,48):
        pairs=[test(n,d,h) for d in (0,1,n//2,n) for h in (n,3*n,n*n)]
        print("n",n,"models",len(pairs),"max parity ratio","%.7g"%max(a for a,b in pairs),
              "max second difference ratio","%.7g"%max(b for a,b in pairs))
        tally["model count"]+=len(pairs)
        tally["coefficient identities"]+=len(pairs)*(2*n+1)
    for key in sorted(tally):
        print(key,tally[key])
