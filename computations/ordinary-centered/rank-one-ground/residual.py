"""Compute the single residual operator at a quadratic ground of rank one.
Use (x,y,Z...,X...) exponents. The separate integer i in a basis key is
the x exponent of the auxiliary monomial x^i y^(e-i).
"""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(1,str(Path(__file__).resolve().parent.parent/"orthogonal-flags"))
from rotation import kernel
assert __debug__


def modes(sigma,theta):
    p = 2+len(sigma)
    for small in product(*(range(i+1) for i in sigma+theta)):
        s,t = sum(small[:p-2]),sum(small[p-2:])
        if not s+t:
            continue
        for i in range(3+t-s):
            j = 2+t-s-i
            if (t==0 and j) or (t==1 and j>=2):
                continue
            yield (i,j)+small


def basis(sigma,theta,e,degree):
    gen = tuple(sorted(modes(sigma,theta)))
    def visit(start,rem,k):
        if not any(rem):
            if 0<=k<=e:
                yield k,()
            return
        for l in range(start,len(gen)):
            m = gen[l]
            if m[0]>k or any(i<j for i,j in zip(rem,m[2:])):
                continue
            sub = tuple(i-j for i,j in zip(rem,m[2:]))
            for a,rest in visit(l,sub,k-m[0]):
                yield a,(m,)+rest
    return [{key:1} for key in visit(0,sigma+theta,degree)]


def action(sigma,theta,e):
    p = len(sigma)+2
    n = p+len(theta)
    zz,xx = range(2,p),range(p,n)
    def moment(*indices):
        return tuple(indices.count(i) for i in range(n))

    @cache
    def step(m,op):
        out = Counter()
        def term(i,j,prefactor=(),scalar=1,contract=False):
            if not m[j] or (contract and not m[i]):
                return
            a = list(m)
            a[j] -= 1
            a[i] += -1 if contract else 1
            # [y^2] = 1, the other pure core moments and the chosen
            # translation coordinates are zero.
            if not any(a[2:]):
                if a[0]:
                    return
            elif (sum(a[p:])==0 and a[1]) or (sum(a[p:])==1 and a[1]>=2):
                return
            else:
                prefactor += (tuple(a),)
            out[tuple(sorted(prefactor))] += scalar*m[j]*(m[i] if contract else 1)
        if op in ("N","linear"):
            term(0,1)
            if op=="N":
                for z in zz:
                    term(1,z,(moment(0,z),),-1)
                for j in xx:
                    term(0,j,(moment(0,0,1,j),),-2,True)
                    for z in zz:
                        term(z,j,(moment(0,1,z,j),),-2,True)
        else:
            term(*op)
        return tuple(out.items())

    def act(f,op):
        out = Counter()
        for (a,mon),v in f.items():
            if op in ("N","linear") and a<e:
                out[a+1,mon] += (e-a)*v
            for m,q in Counter(mon).items():
                rem = list(mon)
                rem.remove(m)
                for prefactor,b in step(m,op):
                    out[a,tuple(sorted(tuple(rem)+prefactor))] += v*q*b
        return {k:v for k,v in out.items() if v}

    tests = [(0,i) for i in zz]+[(j-1,j) for j in (*zz,*xx) if j not in (2,p)]
    return act,tests


def spaces(sigma,theta,c,check=False):
    e = 2+sum(sigma)-sum(theta)
    act,tests = action(sigma,theta,e)
    def highest(j):
        vectors = basis(sigma,theta,e,j)
        for op in tests:
            vectors = kernel(vectors,lambda f:act(f,op))
        return vectors
    domain = highest(c)
    codomain = highest(c+1)
    if check:
        for f in domain:
            g = act(f,"N")
            assert all(not act(g,op) for op in tests)
            assert all(i+sum(m[0] for m in mon)==c+1 for i,mon in g)
    full = kernel(domain,lambda f:act(f,"N"))
    linear = kernel(domain,lambda f:act(f,"linear"))
    return len(domain),len(codomain),len(full),len(linear)


if __name__=="__main__":
    print("sigma=(3), theta=(5). Dimensions at c and c+1, kernel, linear kernel")
    for c in range(6,19,2):
        print(c,*spaces((3,),(5,),c,True),flush=True)
