"""Test the ground differential, both translations and the central contraction exactly."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import permutations,product
from math import factorial,prod
from random import Random
assert __debug__


def shifted(m,i,k):
    return m[:i]+(m[i]+k,)+m[i+1:]


@cache
def invariant(q):
    e=q+q%2
    # det^q for q even. For q odd use all q-minors of q+1 columns.
    blocks=[tuple(i for i in range(e) if i!=j) for j in range(e)] if q%2 else [tuple(range(q))]*q
    perms=[(a,(-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])) for a in permutations(range(q))]
    p=Counter()
    for term in product(perms,repeat=e):
        m=[[0]*q for i in range(e)]
        for indices,(a,sign) in zip(blocks,term):
            for i,j in zip(indices,a): m[i][j]+=1
        p[tuple(sorted(map(tuple,m)))]+=prod(s for a,s in term)
    return {m:x for m,x in p.items() if x}


def project(g,q):
    e=q+q%2
    D=0
    v=Counter()
    for m,x in invariant(q).items():
        f=[g(w,0,0) for w in m]
        D+=x*prod(f)
        for i,w in enumerate(m): v[w]+=x*prod(f[:i]+f[i+1:])
    assert D!=0
    v={m:Q(a,e*D) for m,a in v.items() if a}
    assert sum(c*g(m,0,0) for m,c in v.items())==1
    for i,j in product(range(q),repeat=2):
        assert sum(c*m[j]*g(shifted(shifted(m,j,-1),i,1),0,0)
                   for m,c in v.items() if m[j])==int(i==j)
    s=tuple(sum(c*m[i]*g(shifted(m,i,-1),1,0)
                for m,c in v.items() if m[i]) for i in range(q))
    t=tuple(sum(c*g(shifted(m,i,1),0,1) for m,c in v.items())/2 for i in range(q))
    return D,v,s,t


def exponential(poly,op):
    ans=poly.copy()
    k=0
    while poly:
        k+=1
        nxt=Counter()
        for key,a in poly.items():
            for b,val in op(*key): nxt[b]+=Q(val*a,k)
        poly={b:x for b,x in nxt.items() if x}
        ans.update(poly)
    return ans


def action(g,u,t,joint=0,shear=False):
    def J(m,y,x):
        if y and x and joint:
            yield (m,y-1,x-1),joint*y*x
    def L(m,y,x):
        if x:
            for i,n in enumerate(m):
                if n and t[i]:
                    yield (shifted(m,i,-1),y,x-1),n*x*t[i]
    def R(m,y,x):
        if y:
            for i,k in enumerate(u):
                if k:
                    yield (shifted(m,i,1),y-1,x),k*y
    def E(m,y,x):
        if shear and m[-1]:
            yield (shifted(shifted(m,len(m)-1,-1),0,1),y,x),m[-1]
    @cache
    def evaluate(m,y,x):
        p=Counter({(m,y,x):1})
        for op in [J,L,R,E]: p=exponential(p,op)
        return sum(c*g(*k) for k,c in p.items())
    return evaluate


def image(g,q):
    D,v,s,t=project(g,q)
    translated=action(g,tuple(-a for a in s),tuple(-a for a in t))
    z=[sum(c*translated(m,k,k) for m,c in v.items()) for k in range(5)]
    assert z[0]==1
    # On the source dehomogenized at [1]=1 the central flow shifts z1 by its parameter.
    def central(k):
        return sum(Q((factorial(k)//factorial(k-h))**2,factorial(h))
                   *(-z[1])**h*z[k-h] for h in range(k+1))
    assert central(1)==0
    return tuple(D**(3*k)*central(k) for k in (2,3,4))


def sample(seed,q):
    rng=Random(seed)
    @cache
    def g(m,y,x):
        assert sum(m)+y-x==q and min(m+(x,y))>=0
        return Q(rng.randrange(1,100))
    return g


def run():
    for q in (1,2,3):
        tests=0
        values=[]
        zero=(0,)*q
        u=tuple(i+1 for i in range(q))
        t=tuple(-2*i-1 for i in range(q))
        for seed in range(3):
            g=sample(340+seed,q)
            a=image(g,q)
            values.append((a[0]**2,a[2]))
            D,v,s0,t0=project(g,q)
            for U,T,j in [(u,zero,0),(zero,t,0),(zero,zero,3),(u,t,-2)]:
                g1=action(g,U,T,j)
                D1,v1,s1,t1=project(g1,q)
                assert D==D1 and v==v1
                assert s1==tuple(x+y for x,y in zip(s0,U))
                assert t1==tuple(x+y for x,y in zip(t0,T))
                assert image(g1,q)==a
                tests+=3
            if q>1:
                assert image(action(g,zero,zero,shear=True),q)==a
                tests+=3
            e=q+q%2
            assert image(lambda m,y,x:2**m[0]*g(m,y,x),q)==tuple(
                c*2**(3*k*e) for c,k in zip(a,(2,3,4)))
            assert image(lambda m,y,x:3*g(m,y,x),q)==tuple(
                c*3**(3*k*e) for c,k in zip(a,(2,3,4)))
            tests+=6
        assert any(x*v-y*u for x,y in values for u,v in values)
        print('q',q,'ground polynomial terms',len(invariant(q)),'exact output checks',tests,
              'rank on two degree-four inputs 2')


if __name__=='__main__':
    run()

