"""Exact tests of the orbit separation and the block recovery identity."""
from collections import Counter
from functools import cache
from itertools import combinations,permutations
from math import factorial,prod
from pathlib import Path
from random import Random
import sys
from coefficients import centered
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'three-sites'))
import recovery as rec
from recovery import poly,Poly

def determinant(matrix):
    @cache
    def minor(cols):
        if not cols:return 1
        row=matrix[len(matrix)-len(cols)]
        return sum((-1)**i*row[j]*minor(cols[:i]+cols[i+1:])
                   for i,j in enumerate(cols) if row[j]!=0)
    return minor(tuple(range(len(matrix))))

def orbit(k,rng,st):
    # A whole flag whose intermediate exterior lines have trivial stabilizer.
    a=[tuple(rng.randrange(-97,98) for _ in range(k)) for i in range(k)]
    assert determinant(a)
    a.append(tuple(-sum(z) for z in zip(*a)))
    for r in range(1,k):
        L=list(combinations(range(k+1),r))
        vals={I:determinant([a[i][:r] for i in I]) for I in L}
        def coord(v):
            return (-1)**sum(x>y for i,x in enumerate(v) for y in v[i+1:])*vals[tuple(sorted(v))]
        base=next(I for I in L if vals[I])
        for pi in permutations(range(k+1)):
            if pi==tuple(range(k+1)):continue
            new0=coord(tuple(pi[i] for i in base))
            for I in L:
                new=coord(tuple(pi[i] for i in I))
                if vals[base]*new-vals[I]*new0:break
            else:raise AssertionError((k,r,pi))
            # The functional new * coordinate_base - new0 * coordinate_I
            # separates identity from pi, even if a tested entry vanishes.
            st['permuted exterior lines separated']+=1
        for _ in range(5):
            t=[rng.randrange(3) for _ in range(k)]
            t[r-1]+=factorial(k+1)-1
            tau=tuple(sum(t[i:]) for i in range(k) if sum(t[i:]))
            assert centered(k+1,tau)>0
            st['positive distinguished characters']+=1

def quadratic(k,st):
    v=tuple(range(1,k+1))+(-k*(k+1)//2,)
    q=sum(x*x for x in v)
    assert sum(v)==0 and len({abs(x) for x in v})==k+1
    for z in permutations(v):
        s=prod(q*(z[0]**2-v[j]**2) for j in range(1,k+1))
        if s:
            s*=prod(v[0]*z[i]-v[j]*z[0] for i in range(1,k) for j in range(i+1,k+1))
        assert bool(s)==(z==v)
        st['quadratic separation evaluations']+=1
    m=k*(k+3)//2
    for base in range(3):
        tau=(m+base,)*(k-1)+((base,) if base else ())
        assert centered(k+1,tau)>0
        st['positive quadratic separation characters']+=1

def recover(k,r,F,rng,st):
    # rho=(r), beta=(r^k), tau=(r^(k-1)), eta=(2,2).
    # The coupled polynomial is a sum of rth powers of affine-volume
    # determinants with one free row, times the squared free Y determinant.
    rec.H=r
    E=next(e for e in (2,4,6) if k*e+min(F-2,0)>r)
    mat=[tuple(rng.randrange(-5,6) for _ in range(k)) for i in range(k)]
    while not determinant(mat):mat[0]=tuple(rng.randrange(-5,6) for _ in range(k))
    basis=determinant(mat)
    zero=tuple(-sum(z) for z in zip(*mat))
    b=[v+(0,0) for v in mat]
    free=[]
    for i in range(2):
        z=Poly({(i,1-i):1})
        free.append(tuple(z*rng.randrange(1,5) for _ in range(k))+((2,1) if i else (3,-2)))
    b.append(tuple(a-y-w for a,y,w in zip(zero+(0,0),*free)))
    b.extend(free)
    sites=tuple(range(k+3))

    @cache
    def scalar(I):
        return determinant([b[i][:k] for i in I])

    @cache
    def mixed(I):
        return determinant([b[i] for i in I])

    def coupling(rows,other):
        val=0
        for I in combinations(range(k+1),k):
            p=rows[I[0]]
            d=[tuple(x-y for x,y in zip(rows[j],p)) for j in I[1:]]
            for row in other:val+=determinant(d+[row[:k]])**r
        return val

    result=poly(0)
    # The k! orders within the pivot rows agree since E and u are even.
    for block in combinations(sites,k+1):
        rest=tuple(j for j in sites if j not in block)
        fac=poly(0)
        for omit in block:
            I=tuple(j for j in block if j!=omit)
            value=mixed(tuple(sorted(I+rest)))**2
            for h in block:
                A=tuple(j for j in block if j!=h)
                value*=scalar(A)**(E+(F-2)*int(h==omit))
            if block[-1]>k:
                assert value==0
                st['incorrect block orders killed']+=factorial(k)
            fac+=value
        if fac!=0:
            result+=factorial(k)*fac*coupling([b[i][:k] for i in block],[b[i] for i in rest])
    expected=factorial(k+1)*basis**((k+1)*E+F)*coupling(mat+[zero],free)
    expected*=determinant([w[-2:] for w in free])**2
    assert all(sum(m)>=r for m in result.d)
    top=Poly({m:x for m,x in result.d.items() if sum(m)==r})
    assert top==expected and top!=0
    st['nonzero block recoveries']+=1
    st['nonzero with extra pivot power']+=int(F>0)
    st['higher free-degree terms']+=sum(sum(m)>r for m in result.d)

if __name__=='__main__':
    st=Counter()
    rng=Random(15504)
    for k in range(2,9):quadratic(k,st)
    for k in (3,4,5,6):
        orbit(k,rng,st)
        for r in (2,4):
            for F in (0,2):
                for _ in range(4):recover(k,r,F,rng,st)
    for key,v in sorted(st.items()):print(key,v)
