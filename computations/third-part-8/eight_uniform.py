"""Tables for the odd-gap proof at third part eight, d >= 23."""
from ternary_gaussian import (extract, D, add, shift, mul, binom, ev, slice_poly,
                              base, divide, clean, defaultdict)
from functools import cache
from math import factorial, lcm, comb, prod
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as cwr
from check_height_two import diffs
from check_eight_fixed import cost, match, residue, options

def den(i):
    return {2:2,3:3,5:3,6:2}.get(i,0)

@cache
def tables(e):
    assert e in (1,3)
    d=180+e
    rows,E=extract(8,d,4)
    def split(p):
        return {(i,round(j/d),j-d*round(j/d)):c for (i,j),c in p.items()}
    out={i:split(mul(p,D(den(i)))) for i,p in rows.items()}
    out[4]=split(mul(E,binom(0,2)))
    return out

@cache
def group(e):
    A=defaultdict(list)
    for (i,v,k),c in tables(e)[4].items():
        assert i%2==0 and (v+k)%2==0 and -26<=k<=70 and abs(v)<=4 and abs(i)<=6
        A[-i//2,-v].append((k,c))
    return A

P=[1]+[0]*10000
for i in range(1,7):
    for j in range(i,len(P)):P[j]+=P[j-i]

@cache
def g(e,i,v,z):
    return sum(P[(z-k)//2]*c for k,c in group(e)[i,v] if z>=k and (z-k)%2==0)

def raw(a,d,h):
    return sum(g(d%4,i,v,2*i*a+v*d-2*h)for i,v in group(d%4))

def subst(A,d):
    V=defaultdict(int)
    for (i,v,k),c in A.items():V[i,v*d+k]+=c
    return clean(V)

def quot(p,n):
    for j in range(1,n+1):p=divide(p,0,2*j)
    return p

def sides(d):
    R=tables(d%4)
    return {i:quot(subst(p,d),den(i))for i,p in R.items() if i!=4}

def identity(d):
    p=mul(slice_poly(8,d),binom(0,2))
    for i,r in sides(d).items():
        intervals=add(*({(-2,1-j):c,(2,1+j):-c}for (k,j),c in r.items()))
        p=add(p,shift(mul(base(d,i,8),D(8),intervals),c=-1))
    assert p==mul(base(d,4,8),subst(tables(d%4)[4],d),binom(0,14),binom(0,16)),d

def signs():
    for e in (1,3):
        T=tables(e)
        assert T[4]=={(-i,-v,44-k):-c for (i,v,k),c in T[4].items()}
        for i,C in T.items():
            if i==4:continue
            assert all(j==2 and abs(v)<=i and -26<=k<=26 and (v+k)%2
                       for j,v,k in C)
            assert all(sum(c for (j,u,k),c in C.items() if u==v)==0
                       for v in set(u for j,u,k in C) if den(i))
        assert T[1]=={(2,v,k):1 for v,k in [(-1,2),(-1,4),(1,-2),(1,-4)]}
        for i,j0 in [(0,-1),(5,0),(6,-19),(7,0),(8,0)]:
            assert min(v*23+k for j,v,k in T[i])>=j0 and min(v for j,v,k in T[i])>=0
        assert min(k for j,v,k in T[2] if v==-2)==-3 and min(v for j,v,k in T[2])==-2
        assert min((v+2)*23+k for j,v,k in T[2])>=-3
        left=quot({(j,k):c for (j,v,k),c in T[3].items() if v==-3},3)
        assert min(k for j,k in left)==-10 and max(k for j,k in left)<=10
        assert min(left.values())>0 and max(left.values())<=19
        assert min(v*23+k for j,v,k in T[3] if v!=-3)>=-7
        assert all(v>=0 or v==-3 for j,v,k in T[3])
    for d in range(23,105,2):
        W=sides(d)
        for i,p in W.items():
            assert min(p.values())>=0
            if i==2:assert max(p.values())<=9
        if d<81:continue
        # The last twelve samples are the second points on the progressions.
        if d>=93:continue
        V=sides(d+12)
        for i in (2,3,5,6):
            points=sorted(set((v,k)for _,v,k in tables(d%4)[i]))
            for (v,k),(u,l) in zip(points,points[1:]):
                a,b=v*d+k,u*d+l
                assert a<b and (u==v or b-a>=12)
                assert u!=v or b-a<=24
                for j in list(range(a,min(a+12,b)))+list(range(max(a,b-12),b)):
                    # If both ends overlap, check each applicable continuation.
                    for step in {s for s,ok in [(v,j<a+12),(u,j>=b-12)] if ok}:
                        delta=V[i].get((2,j+12*step),0)-W[i].get((2,j),0)
                        assert delta>=0 and (i!=2 or delta==0),(d,i,j,delta)
    print('All outer signs and bounds checked',flush=True)

@cache
def E(d):
    return divide(subst(tables(d%4)[4],d),0,2)

def poles():
    count=0
    # The table numerator R=(1-q)E has a seventh-order zero at q=1.
    for n,orders in [(1,7),(2,3),(3,1)]:
        step=lcm(4,2*n)
        for d in range(23,23+step*orders,2):
            for a in range(13,13+n*orders):
                for j in range(orders):
                    assert not any(residue(subst(tables(d%4)[4],d),n,a,j))
    for n in (4,5):
        for d in range(23,23+lcm(4,2*n),2):
            for a in range(13,13+n):
                R=residue(E(d),n,a)
                if any(R):
                    rule,c,bound,C=match(d,n,a,R)
                    assert c*bound<=(1 if n==4 else 10)
                    count+=1
    for d in range(23,35,2):
        for a in range(13,19):
            R=residue(E(d),6,a)
            if any(R):
                six,c,bound,C=match(d,6,a,R)
                assert c*bound<=1
                count+=1
            else:six=None
            def three(a,d):
                Q=ev(E(d),a)
                if six:
                    table={key:C0 for key,C0,_ in options(d,6,a)}
                    Q=add(Q,shift(table[six],c=-1))
                return residue(Q,3,0,1)
            U=three(a,d)
            V=three(a+6,d)
            W=three(a,d+12)
            if not any(U) and not any(V) and not any(W):continue
            rule,c,bound,C=match(d,3,a,U)
            assert bound==1 and abs(rule[0])==1 and c+12<=a+d+60
            row=residue(C,3,0,1)
            j=next(i for i,x in enumerate(row)if x)
            for T,limit in [(V,6),(W,12)]:
                step=T[j]//row[j]-c
                assert 0<=step<=limit and all(v==(c+step)*u for u,v in zip(row,T))
            count+=1
    print(count,'nonzero rules for poles',flush=True)

def upper():
    for e in (1,3):
        for (i,v),terms in group(e).items():
            if (i,v) in [(3,4),(3,2),(2,4)]:continue
            assert 2*i<=4 and v<=4
            assert (2*i-4)*55+(v-4)*23-2<min(k for k,c in terms)
        assert min(k for k,c in group(e)[2,4])==-2 and g(e,2,4,-2)==-1
        assert dict(group(e)[3,4])=={k:-c for k,c in group(e)[3,2]}
        f=lambda z:g(e,3,4,z)-g(e,3,4,z-2)
        assert min(k for k,c in group(e)[3,4])==18
        assert all(f(z)>=1 for z in range(18,72,2))
        for z in range(72,192,2):
            coeff=list(diffs([f(z+120*r)for r in range(6)]))
            assert coeff[0]>=1 and min(coeff)>=0
    print('Leading differences checked on 120 progressions',flush=True)

D0=factorial(5)*60**5
@cache
def poly(e,i,v,positive):
    if not positive:return [min(0,min(g(e,i,v,z)for z in range(-26+v%2,1,2)))*D0*32]+[0]*5
    # interpolation in z
    low=None
    for r in range(v%2,120,2):
        z=r+120
        seq=[g(e,i,v,z+120*j)for j in range(6)]
        a=[0]*6
        f=[1]
        for k,c in enumerate(diffs(seq)):
            mul0=c*(D0*32//(factorial(k)*120**k))
            for l,p in enumerate(f):a[l]+=p*mul0
            f=[b-(z+120*k)*c0 for b,c0 in zip([0]+f,f+[0])]
        low=a if low is None else list(map(min,low,a))
    low[0]+=min(0,min(g(e,i,v,z)*D0*32-sum(c*z**i0 for i0,c in enumerate(low)) for z in range(v%2,72,2)))
    return low
def cells(A):
 forms=set(group(1))|set(group(3))|{(0,0),(1,2),(2,4)}
 points={F(0),F(23,A),F(12)}
 for (i,v),(j,u) in combinations(forms,2):
    if u!=v and 0<(p:=F(2*(i-j),u-v))<12:points.add(p)
 points=sorted(points)
 def vec(r,f,up):
    h=f[0]+f[1]*r/2
    q=min(F(1,A),r/23)*up
    d=lcm(r.denominator,h.denominator,q.denominator)
    return (d,int(d*r),int(d*h),int(d*q))
 for x,y in zip(points,points[1:]):
    mid=(x+y)/2
    key=lambda p:2*p[0]+p[1]*mid
    active=sorted((i for i in forms if 0<=key(i)<=4+4*mid),key=key)
    for l,h in zip(active,active[1:]):
        for tri in [[(x,l),(x,h),(y,l)],[(y,l),(y,h),(x,h)]]:
            if len({vec(*v,0)for v in tri})!=3:continue
            for j in range(3):
                if not vec(*tri[j],1)[3]:continue
                yield tuple([vec(*v,0)for v in tri[:j+1]]+[vec(*v,1)for v in tri[j:]])
def polval(form,coefs,V):
    r=[1]
    for a,d,h,w in V:
        v=2*form[0]*a+form[1]*d-2*h
        r=[w*b+v*c for b,c in zip(r+[0],[0]+r)]
    return sum(c*f*(10//comb(5,k))for k,(c,f) in enumerate(zip(coefs,r)))
def lower(A,pen=32):
 count=0
 tests=0
 for V0 in cells(A):
    count+=1
    a0,d0,h0,w0=map(sum,zip(*V0))
    for i,v in set(group(1))|set(group(3))|{(1,2)}:
        signs=[2*i*a+v*d-2*h for a,d,h,w in V0]
        assert min(signs)>=0 or max(signs)<=0
    for e in [1,3]:
        L=[((i,v),poly(e,i,v,2*i*a0+v*d0>=2*h0)) for i,v in group(e)]
        for V in cwr(V0,5):
            val=sum(polval(f,p,V)for f,p in L)
            charge=sum((pen*((v[0]+v[1]) if h0<=a0+d0 else 2*v[0]+2*v[1]-v[2]+v[3])*((u[2]+u[3]) if h0<=a0+d0 else 2*u[0]+2*u[1]-u[2]+u[3])+(v[0]+v[1]+60*v[3])*u[3])*prod(s[3] for k,s in enumerate(V) if k!=i and k!=j) for i,v in enumerate(V) for j,u in enumerate(V) if i!=j)
            val-=charge*D0*16
            assert val>=0,(V,e,val)
            tests+=1
 print(count,'tetrahedra,',tests,'polarized signs',flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    signs()
    poles()
    upper()
    lower(55)
    for d in range(23,91,2):identity(d)
    print('34 exact identities for interpolation')
