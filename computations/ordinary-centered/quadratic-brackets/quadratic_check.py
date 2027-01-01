"""Exact checks of donor substitution, U5, and the quadratic test.

A bracket is a sorted string with a for y, b,c for transverse letters.
Products of brackets are sorted tuples. All coefficients are integers.
We clear the common denominator beta! in polarized products.
"""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations,product
from math import comb,factorial,prod

assert __debug__
def clean(f):
    return {k:n for k,n in f.items() if n}

def key(m):
    return tuple(sorted(m))

def poly(*terms):
    return {key(m):a for a,*m in terms}

def mul(*args):
    f={():1}
    for g in args:
        h=Counter()
        for m,a in f.items():
            for n,b in g.items():
                h[key(m+n)]+=a*b
        f=clean(h)
    return f

def inv(f,full=True):
    v=Counter()
    for m,a in f.items():
        for i,w in enumerate(m):
            for k,ch in enumerate(w):
                q=w[:k]+w[k+1:]
                z=m[:i]+m[i+1:]
                if q:v[0,ch,key(z+(q,))]+=a
                if ch=='c' or (full and ch=='b'):
                    b='b' if ch=='c' else 'a'
                    v[1,ch,key(z+(''.join(sorted(q+b)),))]+=a
    assert not clean(v),list(clean(v).items())[:3]

def split(f):
    g=Counter()
    for m,a in f.items():
        for i,w in enumerate(m):
            z=m[:i]+m[i+1:]
            for j in range(1,6):
                g[key(z+('a'*j,'a'*(5-j)+w))]+=a*2*(-1)**j*comb(5,j)
    return clean(g)

@cache
def change(w,donor):
    out=[]
    if donor:
        assert not w.strip('a')
        for i in range(len(w)+1):
            for j in range(len(w)+1-i):
                q='a'*(len(w)-i-j)+'b'*i+'c'*j
                out.append((i,j,q,comb(len(w),i)*comb(len(w)-i,j)))
    else:
        u,v=w.count('b'),w.count('c')
        assert u+v==len(w)
        for i in range(u+1):
            for j in range(v+1):
                q='a'*(i+j)+'b'*(u-i)+'c'*(v-j)
                out.append((i,j,q,(-1)**(i+j)*comb(u,i)*comb(v,j)))
    return out

def expand(f,donor):
    h=defaultdict(Counter)
    for m,a in f.items():
        for c in product(*(change(w,donor) for w in m)):
            i,j=(sum(b[k] for b in c) for k in (0,1))
            h[i,j][key(b[2] for b in c)]+=a*prod(b[3] for b in c)
    return {ij:clean(g) for ij,g in h.items() if clean(g)}

def trans(F,h,r,after=False):
    beta=sum(map(len,next(iter(F))))
    A=expand(F,True)
    H=expand(h,False)
    assert all(i+j<=beta for i,j in H)
    out=Counter()
    for (i,j),f in H.items():
        if not after:
            for _ in range(r):f=split(f)
        g=mul(A.get((i,j),{}),f)
        c=factorial(i)*factorial(j)*factorial(beta-i-j)
        for k,n in g.items():
            out[k]+=c*n
    out=clean(out)
    if after:
        for _ in range(r):out=split(out)
    return out

def lin(z):
    return sum(len(w)==1 for w in z)

def detect(g,m,r,D,t):
    res=Counter()
    for z,v in g.items():
        if lin(z)!=m-r:continue
        if z.count('aaab')+z.count('aaac')!=r:continue
        if z.count('aa')!=t+r:continue
        if D and z.count('a'*D)!=1:continue
        y=[]
        for w in z:
            if 'a' not in w:y.append(w)
            elif w in ('aaab','aaac'):y.append(w[-1])
            elif w!='aa' and w!='a'*D:break
        else:res[key(y)]+=v
    return clean(res)

def quadratic(g,m,beta,t):
    res=Counter()
    for z,v in g.items():
        if lin(z)!=m:continue
        slots=[i for i,w in enumerate(z) if len(w)==2]
        for u in range(min(len(slots),t)+1):
            for J in combinations(slots,u):
                a=sum(z[i].count('b') for i in J)
                keep=tuple(z[i] for i in range(len(z)) if i not in J)
                # Symmetrize positions of the exchanged transverse letters.
                c=(factorial(2*u)*factorial(beta-2*u)
                   *comb(t,u)*v//comb(2*u,a))
                for sub in combinations(range(2*u),a):
                    w=''.join('b' if i in sub else 'c' for i in range(2*u))
                    q=tuple(''.join(sorted(w[i:i+2])) for i in range(0,2*u,2))
                    res[key(keep+q)]+=c
    return clean(res)

def scalar(z,n):
    if n==2:
        return poly((4,z,z*3),(-3,z*2,z*2))
    assert n==3
    return poly((1,z,z,z*4),(-2,z,z*2,z*3),(1,z*2,z*2,z*2))

def high(z,D):
    # Pair from the shifted even power of a scalar difference.
    out=Counter()
    f=factorial(D+2)
    for i in range(D+1):
        out[key((z*(i+1),z*(D+1-i)))]+=((-1)**i *comb(D,i)*f
                                        //((i+1)*(D+1-i)))
    return clean(out)

def run():
    h2=scalar('b',2)
    h3=scalar('b',3)
    L=poly((1,'b'))
    C=poly((1,'b','b','cc'),(-2,'b','c','bc'),(1,'c','c','bb'))
    cases=[(scalar('a',3),h2,0,0),
           (scalar('a',3),h2,1,0),
           (scalar('a',3),h3,1,0),
           (scalar('a',3),C,1,0),
           (scalar('a',3),C,2,0),
           (scalar('a',3),mul(C,L),2,0),
           (scalar('a',3),mul(C,L,L),2,0),
           (scalar('a',3),mul(C,C),1,0),
           (scalar('a',3),mul(h2,C),1,0),
           (scalar('a',3),mul(h2,L,L),2,0),
           (mul(scalar('a',2),scalar('a',2)),mul(h2,h2),0,0),
           (mul(scalar('a',2),scalar('a',3)),mul(h2,C),0,0),
           (mul(high('a',6),scalar('a',2)),mul(h2,L),0,6)]
    stats=Counter()
    for F,h,r,D in cases:
        inv(F)
        inv(h,False)
        m=min(lin(z) for z in h if lin(z)>=r)
        assert r<=m
        beta=sum(map(len,next(iter(F))))
        t=(beta-D)//2
        c=F[key(('aa',)*t+(('a'*D,) if D else ()))]
        expected=quadratic(h,m,beta,t)
        expected={z:n*c*(20**r)*factorial(m)//factorial(m-r)
                  for z,n in expected.items()}
        assert expected
        for after in (False,True):
            if after and (r==0 or min(map(lin,h))<r):continue
            g=trans(F,h,r,after)
            inv(g)
            got=detect(g,m,r,D,t)
            assert got==expected,(h,F,r,expected,got)
            stats['tests']+=1
            stats['nonzero coefficients']+=len(g)
            stats['U5 power '+str(r)]+=1
            stats['after donor multiplication']+=int(after)
    print(dict(stats))

if __name__=='__main__':run()
