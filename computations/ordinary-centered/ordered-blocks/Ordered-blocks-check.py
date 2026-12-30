"""Small independent checks of paired block costs, ordered data, and the size estimates."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from random import Random
from math import prod
import runpy
cartan=runpy.run_path('Cartan-check.py')
sign,plus,times,det,multiply=(cartan[k] for k in ('sign','plus','times','det','multiply'))

def affine(matrix):
    w=len(matrix)
    full=[[{0:1}]*(w+3)]+matrix
    def minor(cols):
        return det([[r[c] for c in cols] for r in full])
    core=list(range(w+1))
    return [minor(core)]+[minor([s if i==c else i for i in core])
        for s in (w+1,w+2) for c in core]

def pref(F,N,K,r):
    w=(len(F)-3)//2
    ans={}
    for c in range(w+1):
        P=[]
        for i in range(2):
            lin=plus(times(F[1+i*(w+1)+c],{0:w+1}),times(F[0],{0:-1}))
            P.extend([lin]*r[i])
        ans=plus(ans,multiply(P))
    return multiply([F[0]]*N+F[1:]*K+[ans])

def prefix_cases():
    cases=0
    for w in (1,2):
        for n in (1,2):
            for r in ((1,1),(2,2),(1,3)):
                K=2
                N=n+2
                q=N+2*(w+1)*K+sum(r)
                for z in ((2,3),(-3,5)):
                    base=[[-1]+[int(i==j) for j in range(w)]+[0,0] for i in range(w)]
                    X=[[val+(i+1)*(z[j-w-1] if j>w else 1) for j,val in enumerate(row)] for i,row in enumerate(base)]
                    F=affine([[{0:a} for a in row] for row in X])
                    line=[plus(a,{1<<b: (w+1 if j==0 else 1) for b in range(n)}) for j,a in enumerate(F)]
                    polar=pref(line,N,K,r).get((1<<n)-1,0)
                    val=0
                    for cols in product(permutations(range(w+1)),repeat=n):
                        m=[[{0:a} for a in row] for row in X]
                        for b,p in enumerate(cols):
                            for i in range(w):
                                m[i][p[i+1]][1<<(w*b+i)]=1
                        val+=prod(sign(p) for p in cols)*pref(affine(m),N,K,r).get((1<<(w*n))-1,0)
                    normal=prod(q-i+h for i in range(n) for h in range(w))
                    assert val*prod(range(q-n+1,q+1))==polar*normal
                    cases+=1
    return cases

def costs():
    # Cyclic exchanges allowed in every direction. A and B physically
    # overlap in their ranges, so the correction by i^2 is important.
    checks=0
    for k in range(2,6):
        for u in combinations(range(1,8),k):
            for p in permutations(range(k)):
                for b in product(range(2),repeat=k):
                    def value(i,j):
                        r=u[j]+(j+1)*b[j]
                        return 2*(i+1)*r-(i+1)**2*b[j]
                    base=sum(value(i,i) for i in range(k))
                    test=sum(value(i,p[i]) for i in range(k))
                    expected=sum(2*(p[i]-i)*u[p[i]]+(p[i]-i)**2*b[p[i]] for i in range(k))
                    assert base-test==expected>=0
                    assert bool(expected)==any(i!=p[i] for i in range(k))
                    checks+=1
    return checks

def all_orders():
    checks=0
    for k in range(2,6):
        choices=list(product(range(3),range(2)))
        for comb in combinations_with_replacement(choices,k):
            def cost(x):
                return (sum(2*i*h-i*i*b for i,(h,b) in enumerate(x,1)),x[::-1])
            opt=max(permutations(comb),key=cost)
            for b in range(2):
                y=[h for h,c in opt if c==b]
                assert y==sorted(y)
            checks+=1
    return checks

def rank():
    rng=Random(21)
    comparisons=0
    for _ in range(100):
        count,slots=7,6
        q=50
        Q=3
        colors=[rng.randrange(3) for _ in range(slots)]
        sizes=[10,13,15]
        def make():
            seq=[]
            for c in range(3):
                vals=sorted(rng.choices(range(sizes[c]),k=colors.count(c)),reverse=True)
                seq.append(vals)
            return tuple(seq[c].pop() for c in colors)
        cs=set()
        while len(cs)<count:
            cs.add(make())
        cs=list(cs)
        badA=set(rng.sample(range(1,50),slots))
        badB=set(rng.sample(range(1,50),slots))
        bad={(rng.randrange(1,50),rng.randrange(1,slots+1)) for _ in range(q//Q)}
        def choose(x):
            u=0
            old=[0]*3
            ys=[]
            for i,(c,r) in enumerate(zip(colors,x),1):
                steps=1+r//Q-old[c]
                old[c]=r//Q
                while steps:
                    u+=1
                    if u in badA or u+i in badB or (u,i) in bad:
                        continue
                    steps-=1
                ys.append(Q*u+r%Q)
            assert u<=3*slots+2*q//Q
            return ys
        ys=[choose(x) for x in cs]
        def score(p):
            return tuple(sum(y[i]*cs[j][i] for y,j in zip(ys,p)) for i in range(slots))
        mx=score(range(count))
        for p in permutations(range(count)):
            val=score(p)
            assert val<=mx
            assert (val==mx)==all(i==j for i,j in enumerate(p))
            comparisons+=1
    return comparisons

def counts():
    cases=0
    for W,H,J,scl in product((1,2,5,17,123,2**16,2**48),(1,2,3,15,109,2**19),(2,5,197,2**20),(1,2**33)):
        M=W*J
        z=W+1
        P=128*z*H
        l0=(2*z-1).bit_length()
        q=2**12*z*z*l0*M*H*scl
        n=q//(32*P)
        R=q//(16*z)
        F=M*P
        Q=2**10*P
        x=q//(M*H)
        assert n>=z*l0*M and 20*z*R>=q and R>3*F
        assert 20*z*(R-2*M*H)>=q and q>=400*20*z*z*M*H
        log2N=(124+7*(z-1).bit_length()+3*(x-1).bit_length())
        # Natural log(2)<7/10, compare twice log(N) against 0.9 q/(20 z^2).
        assert 14*log2N*20*z*z<9*x
        assert z*(12*R+2)+R+M*H<q
        assert 24*P*n+R*z<q and F+W*M*H<R
        assert (q-H)//z-2>6*R
        assert ((P*(H+1)**2*Q**2).bit_length()+4*H*(27*P//H).bit_length())*2<P
        assert (P//2)*15<8*P-2*H and ((P//2-1-H)//2)*5>=P
        assert 2*H*(101+7*(z-1).bit_length())<P
        assert 3*M*Q+2*q<n*Q and n*Q>=q
        assert P//2+4*(H+1)*(5*W+1)+2*H+1<7*P//8
        cases+=1
    return cases

if __name__=='__main__':
    for title,func in [('Paired prefix contractions',prefix_cases),('Exchange costs',costs),('Optimal orders',all_orders),('Interpolation determinant terms',rank),('Parameter tests',counts)]:
        print(title,func())
