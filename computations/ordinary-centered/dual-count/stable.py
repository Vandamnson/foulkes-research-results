"""Check stable expressions (31)-(35) independently of the original extraction."""
from collections import Counter
from itertools import permutations
from functools import cache
from small import ordinary, centered, sign, partitions, compositions


# Each generator (z degree, torus degree, X degree, exterior or not, eigenvalue).
# Include all monomials of the given X degree. A negative eigenvalue tests
# the reflection trace, not an exterior sign.
def symmetric(weights, degree):
    for i in range(degree+1):
        yield (degree-i)*weights[0][0]+i*weights[1][0],weights[0][1]**(degree-i)*weights[1][1]**i


def generators(kind,N):
    if kind=='row':
        yield 1,0,2,False,1
        for i in range(2,N+1):
            for j in range(i+2):yield i,0,j,False,1
    elif kind=='gap2':
        for i in range(2,N+1):yield i,0,i,False,1
    elif kind in ('torus','reflection'):
        refl=kind=='reflection'
        Y=[(0,1),(0,-1)] if refl else [(1,1),(-1,1)]
        yield 0,0,2,False,1
        for h in (1,2,3):
            for p,e in (Y if refl else [(h,1),(-h,1)]):
                yield 1,p,3-h,False,e
        yield 1,0,3,False,1
        for i in range(2,N+1):
            for j in range(i+3):
                for p,e in symmetric(Y,i+2-j):yield i,p,j,False,e
    elif kind in ('column','odd'):
        for i in range(N+1):
            for j in range(i+3):
                if i==0 and j!=2:continue
                p=i+1-j
                if kind=='column' and p:continue
                yield i,p,j,True,1
                yield i+1,p,j,False,1
    else:raise ValueError(kind)


@cache
def product(kind,N,r,U):
    A=Counter({(0,0,(0,)*r):1})
    for i,p,j,ext,e in generators(kind,N):
        if i>N or j>U:continue
        for w in compositions(j,r):
            new=A.copy()
            for (m,h,alpha),a in A.items():
                for f in range(1,2 if ext else 2+N+U):
                    if m+f*i>N or sum(alpha)+f*j>U:break
                    beta=tuple(x+f*y for x,y in zip(alpha,w))
                    new[m+i*f,h+p*f,beta]+=a*e**f
            A=new
    return A


def schur(A,nu,m,h):
    return sum(sign(p)*A[m,h,tuple(x+p[i]-i for i,x in enumerate(nu))]
               for p in permutations(range(len(nu))))


def stable(nu,N,d,odd):
    U=sum(nu)
    r=max(1,len(nu))
    nu=nu or (0,)
    def part(kind,m=N,h=0):
        return schur(product(kind,N,r,U),nu,m,h)
    if odd:
        assert d==1
        return tuple(sum((-1)**i*part(t,N-i) for i in range(N+1))
                     for t in ('column','odd'))
    t=U+2-N if d==1 else 0
    assert t>=0
    S=part('row' if d==1 else 'gap2')
    tor=sum(part('torus',N,p) for p in range(-t,t+1,2))
    ref=part('reflection') if t%2==0 else 0
    T,rem=divmod(tor+ref,2)
    assert rem==0
    return S,T


def grid():
    tests=Counter()
    outside=Counter()
    witness={}
    # Small ranks here refer to nu, not to lambda.
    for a in (4,5,6,7,8,9,10,11,12,13,14,18,19):
        for d in range(1,3):
            odd=a%2
            if odd and d==2:continue
            b=a+d
            W=a+2
            for N in range(0,4):
                if a>14 and N<3:continue
                for U in (range(2*N+1) if d==1 else [N]):
                    for nu in partitions(U,2,U):
                        if d==2:sigma=nu
                        elif odd:
                            h=a+N-U
                            if h> a-2 or len(nu)>h:continue
                            sigma=tuple(x+1 for x in nu)+(1,)*(h-len(nu))
                        else:
                            u=a+N-U
                            if not max(nu,default=0)<=u<=W:continue
                            sigma=(u,)+nu
                        if len(sigma)>a-2 or max(sigma,default=0)>W:continue
                        pad=sigma+(0,)*(a-1-len(sigma))
                        rho=tuple(W-x for x in reversed(pad) if x!=W)
                        assert rho[0]==W and sum(rho)+W+N==a*b
                        raw=(ordinary(a,b,rho),ordinary(b,a,rho))
                        pred=stable(nu,N,d,odd)
                        assert raw[1]>=raw[0] and pred[1]>=pred[0]>=0
                        name=('odd' if odd else 'even',d)
                        if 6*N<=a:
                            assert raw==pred,(a,b,N,nu,rho,raw,pred)
                            tests[name]+=1
                            if N==3 and raw[0]>0:
                                witness[name]=(a,b,N,nu,raw)
                        else:
                            outside[raw==pred]+=1
                            if raw!=pred and 'outside' not in witness:
                                witness['outside']=(a,b,N,nu,raw,pred)
        centered.cache_clear()
    print('in range by (parity, d)',dict(sorted(tests.items())))
    print('outside range by agreement',dict(sorted(outside.items())))
    for key,value in witness.items():print(key,value)
    # Test the stable Schur positivity directly with a few more letters.
    count=0
    for N in range(5):
        for U in range(2*N+1):
            for nu in partitions(U,3,U):
                for d,odd in [(1,0),(1,1),(2,0)]:
                    if d==2 and N!=U:continue
                    if d==1 and (U<N+2 if odd else U<N-2):continue
                    S,T=stable(nu,N,d,odd)
                    assert T>=S>=0,(N,nu,d,odd,S,T)
                    count+=1
        product.cache_clear()
    print('stable sign checks',count)


if __name__=='__main__':
    assert __debug__
    grid()

