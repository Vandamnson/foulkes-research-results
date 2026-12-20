"""Expand the finite sums in Section 8 and verify both rational identities."""
from itertools import combinations, permutations
from collections import Counter
from math import factorial
from functools import cache
import sympy as s

if not __debug__:
    raise RuntimeError('Use assertions')

x,L=s.symbols('x L')

def parts(v):
    if not v:
        yield ()
        return
    for t in parts(v[1:]):
        yield ((v[0],),)+t
        for i,b in enumerate(t):
            yield t[:i]+((v[0],)+b,)+t[i+1:]


def structures(r):
    """Count signed block patterns for equal and unequal replacements.
    Edge labels 0,1 and 2,3 form the initial pairs. The other r labels are y.
    """
    a,b=Counter(),Counter()
    init = ((0,1),(2,3))
    for z in combinations(range(4),r):
        labels=[j for j in range(4+r) if j not in z]
        for j in (1,2,3):
            final=((labels[0],labels[j]),tuple(t for t in labels[1:] if t!=labels[j]))
            eig=[0,0]
            for sig in permutations(z):
                def conv(i):
                    return i if i<4 else sig[i-4]
                i = int(conv(final[0][0])//2!=conv(final[0][1])//2)
                eig[i]+=1
            # The two pairings must both refine any intermediate partition.
            com=[{i} for i in range(4+r)]
            for v,w in init+final:
                v1=next(c for c in com if v in c)
                w1=next(c for c in com if w in c)
                if v1!=w1:
                    com.remove(w1)
                    v1.update(w1)
            for t in parts(com):
                A=[]
                for part in t:
                    B=set().union(*part)
                    e,f=(sum(i in B for i,j in ps) for ps in (init,final))
                    A.append((len(B),max(e,f),min(e,f)))
                key=tuple(sorted(A))
                a[key]+=eig[0]*(-1)**(len(t)+r)
                b[key]+=eig[1]*(-1)**(len(t)+r)
    return a,b


@cache
def G(u,e,f):
    """Each additional vertex differentiates the exponential series."""
    assert u>e>=f>=0 and e<=2
    if u==e+1:
        if f==0: return 1/(1-x)
        if f==1: return (L-(x if e==2 else 0))/x**e
        if f==2: return L/x-(L-x)/x**2
    p=G(u-1,e,f)
    return s.factor(s.diff(p,x)+s.diff(p,L)/(1-x))


def total(r):
    a,b=structures(r)
    def do(c):
        return s.factor(sum(v*s.prod(G(*t) for t in k) for k,v in c.items())*(1-x)/factorial(r))
    return do(a),do(b)


def row(p,r):
    # The logarithmic and rational parts must have the stated form.
    p = s.expand(p)
    first = s.apart(p.coeff(L,0),x)
    A = s.limit(first*(1-x),x,1)
    bpoly = s.apart(p.coeff(L,1),x)
    b = [bpoly.coeff(x,-r-j) for j in range(4)]
    d = s.apart(p.coeff(L,2),x).coeff(x,-r-2)
    diff = s.apart(p-A/(1-x)-L*sum(b[j]/x**(r+j) for j in range(4))
                   -d*L**2*(1/x**(r+2)-1/x**(r+1)),x)
    # Only strictly negative Laurent powers with no logarithm may remain.
    assert not diff.has(L)
    assert all(term.as_coeff_Mul()[1]==x**term.as_powers_dict()[x]
               and term.as_powers_dict()[x]<0
               for term in s.Add.make_args(diff) if term)
    return [A]+b+[d]


def coefficient(c,h,r,line):
    A,*b,d = line
    num = A+sum(b[j]/(c+j) for j in range(4))
    num += 2*d*((h+1/(c+1))/(c+2)-h/(c+1))
    return num/s.ff(c,r)


if __name__=='__main__':
    c,h=s.symbols('c h')
    q=[total(r) for r in range(5)]
    for name,t,expected in [
            ('constant',1,-(2*c*h-3*c-2)/(c*(c-3)*(c+2))),
            ('sum-zero',-s.Rational(1,2),-2*(c*h-1)/(c*c*(c-1)))]:
        print(name,"r A b0 b1 b2 b3 d")
        result=0
        for r,(p,v) in enumerate(q):
            line=row(p+t*v,r)
            if name=='sum-zero' and r>2:
                assert not any(line)
            print(r,*line)
            result += coefficient(c,h,r,line)
        assert s.cancel(result-expected)==0
        print("normalized eigenvalue",s.factor(result))
