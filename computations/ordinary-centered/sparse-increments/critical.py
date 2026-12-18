"""Test every possible constituent at the next degree via a single weight."""
from functools import cache
from random import Random
from math import prod
from itertools import product
from increments import sites

BITS=13
P=(1<<BITS)-1
assert all(P%i for i in range(2,91))  # sqrt(8191) < 91

class Packed:
    # Base 2^32 digits. Before reduction each digit is at most (P-1)*P.
    # The two folds use 2^13 == 1 mod P. Normalize P to 0 at the end.
    def __init__(self,N):
        self.N=N
        self.ones=((1<<(32*N))-1)//((1<<32)-1)
        self.mask=P*self.ones
        self.pivots={}
    def reduce(self,v):
        lo=self.mask
        v=(v&lo)+((v>>BITS)&lo)
        v=(v&lo)+((v>>BITS)&lo)
        return v-(((v+self.ones)>>BITS)&self.ones)*P
    def add(self,col):
        v=int.from_bytes(b''.join(x.to_bytes(4,'little') for x in col),'little')
        while v:
            shift=32*(((v&-v).bit_length()-1)//32)
            c=(v>>shift)&P
            assert 0<c<P
            if shift not in self.pivots:
                self.pivots[shift]=self.reduce(v*pow(c,-1,P))
                return True
            v=self.reduce(v+(P-c)*self.pivots[shift])
        return False

def test_packed():
    rng=Random(92)
    e=Packed(64)
    for _ in range(256):
        digits=[rng.randrange(P*P) for _ in range(64)]
        digits[0]=P*P-1
        digits[1]=P
        digits[2]=2*P-1
        v=sum(c<<(32*i) for i,c in enumerate(digits))
        assert e.reduce(v)==sum((c%P)<<(32*i) for i,c in enumerate(digits))

@cache
def profiles(u):
    if not any(u):return ((),)
    out=[]
    for m in product(*(range(t+1) for t in u)):
        if sum(m)<2:continue
        for tail in profiles(tuple(t-i for t,i in zip(u,m))):
            if not tail or m<=tail[0]:out.append((m,)+tail)
    return tuple(out)

def check(n,r):
    rng=Random(1249+31*n+r)
    w=(n,)+tuple((n+i)//(r-1) for i in reversed(range(r-1)))
    T=list(product(*(range(i+1) for i in w[1:])))
    inputs=[]
    for h in T:
        u=(n-sum(h),)+h
        targets=profiles(u)
        vec=tuple(sorted(filter(None,u),reverse=True))
        assert len(targets)==sum(sites(vec,l,2,n) for l in range(1,n//2+1))
        inputs.extend((tuple(t-j for t,j in zip(w[1:],h)),v) for v in targets)
    powers=sorted({m for _,v in inputs for m in v})
    # Multiplicity of the alternating square is floor(|T|/2).
    # The rectangle has multiplicity 1 at this weight by branching.
    target=len(inputs)-len(T)//2-1
    e=Packed(len(inputs))
    positions={v:j for j,v in enumerate(T)}
    shifts=[[(i+1,positions[h[:i]+(x-1,)+h[i+1:]]) for i,x in enumerate(h) if x]
            for h in T]
    inputs=[(positions[h],v) for h,v in inputs]
    for trial in range(target+12):
        U=[tuple(rng.randrange(P) for j in range(r)) for i in range(n-1)]
        U.append(tuple(-sum(z)%P for z in zip(*U)))
        # All polarization coefficients from the product of n linear forms.
        pol=[1]+[0]*(len(T)-1)
        for a in U:
            pol=[(c*a[0]+sum(a[i]*pol[h] for i,h in tt))%P
                   for c,tt in zip(pol,shifts)]
        table=[[tuple(pow(c,j,P) for j in range(h+1)) for c,h in zip(u,w)] for u in U]
        power={m:sum(prod(row[i][b] for i,b in enumerate(m)) for row in table)%P
               for m in powers}
        e.add([pol[h]*prod(power[m] for m in v)%P for h,v in inputs])
        if len(e.pivots)==target:break
    assert len(e.pivots)==target,(n,r,target,len(e.pivots))
    return w,len(inputs),len(e.pivots),len(inputs)-target

if __name__=='__main__':
    test_packed()
    print('prime',P)
    print('n letters weight input rank kernel')
    for n,r in [(4,3),(5,3),(6,4),(7,4),(8,3),(9,3)]:
        print(n,r,*check(n,r),flush=True)
