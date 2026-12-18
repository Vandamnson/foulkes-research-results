"""Independent full ordinary calculation for the double and triple checks.

The power of z here counts sites. Pack the z-coefficients in disjoint fields
of an integer, with a rigorous field width from the total dimension.
"""
from math import comb
from coefficients import steps,atoms,centered

def packed(n,c,m,k):
    limit=m+k-1
    side=limit+1
    maximum=comb(comb(c+k,k)+n-1,n)
    width=maximum.bit_length()
    mask=(1<<(width*(n+1)))-1
    f=[0]*(side**k)
    # x^0 contributes the complete list of site counts.
    f[0]=mask//((1<<width)-1)
    def index(t):
        s=0
        for x in t:s=s*side+x
        return s
    for v in atoms((limit,)*k,c):
        if not any(v):continue
        shift=index(v)
        if k==3:
            for i in range(v[0],side):
                for j in range(v[1],side):
                    start=(i*side+j)*side
                    for h in range(start+v[2],start+side):
                        f[h]+=(f[h-shift]<<width)&mask
        else:
            assert k==2
            for i in range(v[0],side):
                for h in range(i*side+v[1],(i+1)*side):
                    f[h]+=(f[h-shift]<<width)&mask
    val=sum(sign*(f[index(tuple(m+x for x in d[1:]))]>>(n*width)) for d,sign in steps(k+1))
    assert 0<=val<=maximum
    return val,width

def check(a,k):
    b=a+1
    mu=(b,)*k
    lam=(a*b-k*b,)+mu
    S,w1=packed(a,b,b,k)
    T,w2=packed(b,a,b,k)
    D=centered(b,mu)-centered(a,mu)
    Z=centered(a,mu[1:])
    assert S==centered(a,mu) and T-S>=D-Z
    print(a,b,lam,w1,w2,S,T,T-S,D,Z,D-Z,flush=True)

if __name__=='__main__':
    print('a b lambda bits_S bits_T S T T-S D Z D-Z')
    check(27,2)
    check(21,3)
