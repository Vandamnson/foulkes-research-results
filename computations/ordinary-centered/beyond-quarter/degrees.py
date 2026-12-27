"""Local encoding, exact row balance and simultaneous residue filling."""
from random import Random
from itertools import product
assert __debug__


def test_encoding(d):
    types=set()
    C=200
    for t in range(1,14):
        for s in (range(t+2) if t>1 else (2,)):
            for i,j in product(range(2),repeat=2):
                if i>s or j>t: continue
                for h,k in product(range(s-i+1),range(t-j+1)):
                    mu,nu=s-i-h,t-j-k
                    mask=1-j+2*i
                    a=mask.bit_count()
                    deg=d+t-s
                    assert deg>=1 and deg==d+1+nu+k+C-h-C-mu-a
                    assert (i+j)%2==(1+a)%2 and 1-a==j-i
                    slot=(mask,mu,nu,h+C,k+C)
                    assert slot not in types
                    types.add(slot)
    return len(types)


def test_counts(d,u,v,ell,r,f):
    b=d+ell+r+f
    before=(r-ell)+(2*u+d)-(2*d+2*v)
    after=before-2*(u-d-v)
    assert b-after==2*ell+f
    assert (b-after+f)//2==ell+f
    assert (b-after-f)//2==ell


def fill(d,h,B,G,P):
    B0,G0,P0=B,G,P
    assert B%2==0 and (G-P)%d==0 and h%(4*d)==0
    pair_count=1+(B//2-1)%(2*d)
    # Allocate disjoint t values for all nonadjustable slots.
    used=list(range(10,10+2*(pair_count-1)))
    B-=2*pair_count
    G-=2*d*pair_count+sum(used)
    P-=sum(used)
    count=((P-G)//d)%4
    for i in range(count):
        t0=10+4*d*(i+1)
        T=sum(range(t0,t0+4*d))
        P-=T
        G-=T+4*d*d-d
        B-=4*d
    a=10+16*d
    b=a+1+(P-2*a-1)%h
    G-=a+b
    P-=a+b
    assert G%(4*d)==P%h==B%(4*d)==0
    A,H,N=(B-2*G-P)//(4*d),G//(4*d),P//h
    assert min(A,H,N)>=0
    assert 4*d*A+8*d*H+h*N==B and 4*d*H==G and h*N==P
    assert B0>=B and G0>=G and P0>=P
    return count


if __name__=="__main__":
    rng=Random(5492)
    enc=sum(test_encoding(d) for d in range(2,12))
    print("encoding tests",enc)
    n=0
    seen=set()
    for d in range(2,61):
        for _ in range(650):
            g=10**10+rng.randrange(10**8)
            ell=2*g-rng.randrange(10**5)
            r=ell+rng.randrange(-10**5,10**5)
            test_counts(d,rng.randrange(1,300),rng.randrange(1,300),ell,r,rng.randrange(10**5))
            b=4*g+2*rng.randrange(-10**7,10**7)
            G=g+rng.randrange(-10**7,10**7)
            P=G+d*rng.randrange(-1000,1000)
            h=4*d*rng.randrange(1,300)
            seen.add(fill(d,h,b,G,P))
            n+=1
    assert seen==set(range(4))
    print("balance and residue tests",n,"all four choices reached")
