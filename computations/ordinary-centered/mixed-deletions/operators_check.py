"""Direct rational checks in the regular representation, without Young matrices."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import permutations, combinations
from math import prod, factorial

def subsets(A):
    for i in range(len(A)+1):
        for B in combinations(sorted(A),i):
            yield frozenset(B)

def add(terms):
    z=defaultdict(Q)
    for s,t in terms:
        for i,j in t.items():
            z[i]+=s*j
    return {i:j for i,j in z.items() if j}

@cache
def times(x,y):
    return tuple(x[i] for i in y)

def mul(x,y):
    z=defaultdict(Q)
    for i,b in x.items():
        for j,c in y.items():
            z[times(i,j)]+=b*c
    return {i:j for i,j in z.items() if j}

def multiply(polys):
    seq=iter(polys)
    cur=next(seq)
    for p in seq:cur=mul(cur,p)
    return cur

def sign(pi):
    return (-1)**sum(i>j for a,i in enumerate(pi) for j in pi[a+1:])

def types(n,B):
    for sub in permutations(sorted(B)):
        vals=list(range(n))
        for i,j in zip(sorted(B),sub):vals[i]=j
        unused=set(B)
        t=[]
        while unused:
            i=next(iter(unused))
            h=0
            while i in unused:
                unused.remove(i)
                h+=1
                i=vals[i]
            t.append(h)
        yield tuple(vals),tuple(sorted(t,reverse=True))

def exp_coeff(g,n):
    # Truncated exponential in the power sums by total degree.
    f={():Q(1)}
    z=f
    for k in range(1,n+1):
        tmp=defaultdict(Q)
        for a,b in z.items():
            for e,h in g.items():
                if sum(a)+sum(e)<=n:
                    tmp[tuple(sorted(a+e,reverse=True))]+=b*h/k
        z=tmp
        f=add([(1,f),(1,z)])
    return f

def algebra(n,B,f):
    def centralizer(rho):
        return prod(k**s*factorial(s) for k,s in Counter(rho).items())
    return {pi:centralizer(rho)*f[rho] for pi,rho in types(n,B) if f.get(rho,0)}

def elementary(n,B,k):
    # (-1)^k sum of antisymmetrizers over all subsets of size k.
    return add(((-1)**k,{pi:sign(pi) for pi,rho in types(n,D)})
               for D in subsets(B) if len(D)==k)

def falling_image(j,k,z):
    # Image of t^j (t)_(-k)
    if j==0:return Q(z)**(-k)
    return falling_image(j-1,k-1,z)-k*falling_image(j-1,k,z)

def check(n,centers):
    A=frozenset(range(n))
    ps=list(subsets(A))
    G={(2,):Q(-1,143),(1,1):Q(2,127),(3,):Q(1,1411),
       (2,1):Q(-2,1117),(4,):Q(-1,138043)}
    R={(j,):-sum(Q(c)**(-j) for c in centers)/j for j in range(1,n+1)}
    r=exp_coeff(add([(1,R),(1,{(1,):Q(1)})]),n)
    g=exp_coeff(add([(1,G),(1,{(1,):Q(1)})]),n)
    joint=exp_coeff(add([(1,R),(1,G),(1,{(1,):Q(1)})]),n)
    Rop={B:algebra(n,B,r) for B in ps}
    J={B:algebra(n,B,g) for B in ps}
    div=prod(y-x for j,x in enumerate(centers) for y in centers[j+1:])
    for B in ps:
        u=[elementary(n,B,k) for k in range(len(B)+1)]
        for t in (n+2,n+9):
            v=add((Q(1,prod(t+j for j in range(1,k+1))),e) for k,e in enumerate(u))
            def jm(z):
                return {pi:sign(pi)*z**len(rho) for pi,rho in types(n,B)}
            assert mul(v,jm(t+1))==jm(t)
        mat=[[add((falling_image(j,k,z),e) for k,e in enumerate(u))
              for j in range(len(centers))] for z in centers]
        image=add((Q(sign(pi),div),multiply(mat[i][j] for i,j in enumerate(pi)))
                  for pi in permutations(range(len(centers))))
        assert image==Rop[B],B
    # Both sides of the Boolean expansion, multiplied on the right by J_A.
    terms=[]
    for H in ps:
        dr=add(((-1)**len(E),Rop[A-E]) for E in subsets(H))
        dj=add(((-1)**(len(H)-len(E)),J[A-E]) for E in subsets(H))
        terms.append((1,mul(dr,dj)))
    jointop=algebra(n,A,joint)
    assert add(terms)==jointop
    assert jointop!=mul(Rop[A],J[A])
    assert mul(Rop[A-{0}],J[A-{1}])!=mul(J[A-{1}],Rop[A-{0}])
    print('S',n,'centers',centers,'subsets',len(ps),'joint coefficients',factorial(n),
          'noncommuting restrictions confirmed')

if __name__=='__main__':
    for n in range(3,6):
        for c in [(11,),(7,-12),(13,16,19)]:
            check(n,c)

