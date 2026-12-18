"""Exact checks of the one-site map (8) and the tensor calculation in (10)."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import permutations,product
from math import comb,factorial,isqrt
from random import Random
from direct import atoms

def parameters(k):
    p=F(1,1024*k*k)
    C=128*k
    mass=(k-1)*p
    return p,C,4*(1-mass)+mass*C,mass*C/2

@cache
def images(v):
    # Basis states have orthonormal monomials. Values are masses, not amplitudes.
    k=len(v)
    p,C,_,_=parameters(k)
    a,i=v[:-1],v[-1]
    out={a+(4*i,):1-(k-1)*p}
    for j,x in enumerate(a):
        l,r=divmod(x,4)
        for b,t in ((0,4-r),(1,r)):
            if t==0:continue
            s=6+4*(8*j+2*r+b)
            assert 6<=s<C//2 and s%4==2
            for rem in (s,C-s):
                word=a[:j]+(2*(l+b),)+a[j+1:]+(C*i+rem,)
                assert word not in out
                out[word]=p*t/8
    return out

def decode(w):
    if w[-1]%4==0:
        return w[:-1]+(w[-1]//4,)
    if w[-1]%2:return
    k=len(w)
    C=128*k
    i,r=divmod(w[-1],C)
    s=min(r,C-r)
    if s<6 or s>=C//2:return
    j,y=divmod((s-6)//4,8)
    if j>=k-1 or w[j]%2:return
    r,b=divmod(y,2)
    l=w[j]//2-b
    if l<0 or (b and not r):return
    return w[:j]+(4*l+r,)+w[j+1:-1]+(i,)

def move(v,a,b):
    return tuple(x+int(i==a)-int(i==b) for i,x in enumerate(v))

def single(k):
    rng=Random(740+k)
    p,C,c0,c1=parameters(k)
    n=k-1
    assert c0<=5 and c1<=F(1,16)
    labels=[a+(i,) for a in atoms((5,)*n,5) for i in range(3)]
    labels.extend(tuple(rng.randrange(512) for _ in range(k)) for _ in range(64))
    branches=transfers=0
    for v in labels:
        out=images(v)
        assert sum(out.values())==1
        diag=[F(0)]*k
        mass=defaultdict(F)
        for w,P in out.items():
            assert decode(w)==v and sum(w)<=C*sum(v)+C+2
            if v[-1] or sum(v[:-1])>=3:assert sum(w)>=3
            branches+=1
            for a in range(k):diag[a]+=P*w[a]
            for a,b in permutations(range(k),2):
                if not w[b]:continue
                transfers+=1
                u=move(w,a,b)
                t=decode(u)
                if t is None:continue
                assert max(a,b)<n and v[b]>0 and t==move(v,a,b)
                assert images(t)[u]==P and (w[a]+1)*w[b]==(v[a]+1)*v[b]
                mass[a,b]+=P
        assert diag==[(1-p/2)*x for x in v[:-1]]+[c0*v[-1]+c1]
        for a,b in permutations(range(k),2):
            assert mass[a,b]==(1-2*p if v[b] and max(a,b)<n else 0)
    images.cache_clear()
    return len(labels),branches,transfers

def sqrt_exact(x):
    t=F(isqrt(x.numerator),isqrt(x.denominator))
    assert t*t==x
    return t

def leak(v):
    # Sum over all matrix units of the norm lost by compressing at one site.
    # The Casimir on Sym^r(C^k) has eigenvalue r(r+k-1).
    k=len(v)
    p,_,c0,c1=parameters(k)
    whole=sum(P*sum(w)*(sum(w)+k-1) for w,P in images(v).items())
    inside=sum(((1-p/2)*x)**2 for x in v[:-1])+(c0*v[-1]+c1)**2
    inside+=(1-2*p)**2*sum((v[a]+1)*v[b] for a,b in permutations(range(k-1),2))
    assert whole>=inside
    return whole-inside

def test_state(s,r,I,coeffs):
    # det(B_1,B_2)^s (B_11 B_21)^r times a symmetric x-polynomial
    # of degree I. Its old highest weight is (s+2r,s).
    assert s%2==0 and s+r>=3
    p,_,c0,c1=parameters(3)
    omega=((1-p/2)*(s+2*r),(1-p/2)*s,c0*I+2*c1)
    out={}
    total=extra=0
    for u,i in product(range(s+1),range(I+1)):
        c=coeffs[min(i,I-i)]*(-1)**u*comb(s,u)
        if not c:continue
        a=(s-u+r,u,i)
        b=(u+r,s-u,I-i)
        # In the Fock convention ||x^alpha||^2 = alpha!.
        mass=F(c*c)
        for x in a+b:mass*=factorial(x)
        total+=mass
        extra+=mass*(leak(a)+leak(b))
        for (w,P),(v,Q) in product(images(a).items(),images(b).items()):
            assert (w,v) not in out
            out[w,v]=(1 if c>0 else -1,mass*P*Q)
    assert total and sum(t[1] for t in out.values())==total
    assert all(out[v,w]==t for (w,v),t in out.items())
    raw=sum(P*sum((w[i]+v[i]-omega[i])**2 for i in range(3))
            for (w,v),(_,P) in out.items())
    # Each output after one move has at most two predecessors. Check the
    # cross terms directly, including exact signs and square roots.
    collisions=0
    for j,l in permutations(range(3),2):
        action=defaultdict(list)
        for words,(sgn,P) in out.items():
            for h,w in enumerate(words):
                if not w[l]:continue
                dest=words[:h]+(move(w,j,l),)+words[h+1:]
                action[dest].append((sgn,P*(w[j]+1)*w[l]))
        for terms in action.values():
            raw+=sum(z for _,z in terms)
            if len(terms)>1:
                (a,x),(b,y)=terms
                raw+=2*a*b*sqrt_exact(x*y)
                collisions+=1
    predicted=total*(1-2*p)**2*(2*r)+extra
    assert raw==predicted
    return len(out),collisions

if __name__=='__main__':
    print('k input-labels output-labels generator-moves')
    for k in range(2,8):print(k,*single(k),flush=True)
    print('det-power r x-degree coefficients output-terms collisions')
    for s,r,I in [(2,1,0),(2,2,2),(4,0,4),(4,2,4)]:
        n=I//2+1
        vectors=[tuple(int(i==j) for i in range(n)) for j in range(n)]
        vectors+=[tuple(int(h==i)-int(h==j) for h in range(n))
                  for i in range(n) for j in range(i)]
        if n>1:vectors.append(tuple((-1)**i*(2*i+1) for i in range(n)))
        for v in vectors:print(s,r,I,v,*test_state(s,r,I,v))
