"""Small independent checks of paired block costs, ordered data, and the size estimates."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from random import Random
from math import prod
import runpy
from math import log2, log
from pathlib import Path
assert __debug__

folder=Path(__file__).resolve().parent
source=folder/'Cartan-check.py'
if not source.exists():
    source=folder.parent/'ordered-blocks'/'Cartan-check.py'
cartan=runpy.run_path(str(source))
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
    return multiply([F[0]]*N+F[1:w+2]*K+[ans])

def prefix_cases():
    cases=0
    for w in (1,2):
        for n in (1,2):
            for r in ((1,1),(2,2),(1,3)):
                K=2
                N=n+2
                q=N+(w+1)*K+sum(r)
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


def next_u(u,prev,r):
    return ((u+2*(prev+r)-2)//r+1)*r+1

def costs():
    checks=0
    for k in (2,3,4):
        for rc in product((1,2,4),repeat=k):
            u=[]
            prev=0
            for r in rc:
                u.append(next_u(u[-1] if u else 0,prev,r))
                prev=r
            for p in permutations(range(k)):
                for b in product(range(2),repeat=k):
                    # worst endpoint deviations in each interval
                    def delta(i,j):
                        return (0 if j>=i else rc[j]-1) - b[j]*((j+1)%rc[j])
                    def charge(i,j):
                        h=u[j]+(j+1)*b[j]+delta(i,j)
                        return 2*(j-i)*h-((j+1)**2-(i+1)**2)*b[j]
                    base=sum(charge(i,j) for i,j in enumerate(p))
                    expected=sum(2*(j-i)*(u[j]+delta(i,j))+(j-i)**2*b[j] for i,j in enumerate(p))
                    assert base==expected>=0
                    assert bool(expected)==any(i!=p[i] for i in range(k))
                    checks+=1
    return checks

def literal_groups():
    checks=0
    for W,s,par,ordinary in product(range(1,10),range(2,14),range(2),range(2)):
        K=128*(W+1)
        L=s+2*W+10
        observed={}
        for beta in range(s):
            for group in range(1,5*W+2):
                ell=4*K*L+2*group+ordinary
                epsilon=(ell+beta-par)%2
                p=ell+beta-epsilon
                assert (p-beta+epsilon-4*K*L)//2==group
                assert 4*K*L<=p-beta<=5*K*L
                key=(p,beta)
                assert key not in observed
                observed[key]=group
                checks+=1
    return checks

def profiles():
    checks=0
    for s,W,par in product(range(2,13),range(1,6),range(2)):
        K=128*(W+1)
        for n in range(1,s+1):
            r=1<<(n-1).bit_length()
            for t in range(1,n+1):
                for g in range(1,5*W+2):
                    value=s+par+K*(n+t)+2*g
                    d=s-t
                    assert (value-d)//2>=K*r//4 and (value-d+1)//2<=3*K*r
                    assert (value-s-par)%K==2*g
                    assert (value-s-par)//K==n+t
                    for q in (value-2,value,value+2):
                        w=-q*q+2*q*(s+par+K*n)+2*q*(K*t+2*g)-value*value
                        assert w==-(q-value)**2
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
        q=500
        Q=2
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
        scales=[1,2,4]
        badA=set(rng.sample(range(1,50),slots))
        badB=set(rng.sample(range(1,50),slots))
        bad={(rng.randrange(1,50),rng.randrange(1,slots+1)) for _ in range(q//Q)}
        def choose(x):
            u=0
            old=[0]*3
            ys=[]
            for i,(c,r) in enumerate(zip(colors,x),1):

                zone=scales[c]
                cnt=Q*zone
                steps=1+r//cnt-old[c]
                old[c]=r//cnt
                prev=scales[colors[i-2]] if i>1 else 0
                u=next_u(u,prev,zone)
                while True:
                    shifted=u+(i//zone)*zone
                    if u not in badA and shifted not in badB and (u,i) not in bad:
                        steps-=1
                        if steps==0:
                            break
                    u+=zone
                ys.append(cnt*u+r%cnt)
            assert u<=40*slots+2*q//Q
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
        M=J+W-1
        Z=W+1
        S=J*H
        L=M+H+S+W+2
        K=128*Z
        l0=(2*W+1).bit_length()
        q=2**18*Z**2*l0*L*scl
        n=q//(256*K)
        R=q//(16*Z)
        P=10*K*L
        x=q//L
        assert (9*K+2*(W-1))*L<R
        assert Z*(12*R+2)+R+2*L<q
        assert 192*K*n+R*Z+H<q
        assert 26*L*2**16*K+3*q<n*2**16*K
        assert R-4*L>=q/(20*Z)
        assert 2*log(2)*(1000+60*log2(Z)+5*log2(x))<0.9*x/(20*Z**2)
        assert H+2+2*K*(H+1)+10*W+2<3*K*L-1
        assert 4*K*L+H+10*W+3<=5*K*L
        assert 0.6*K-10-(69+7*log2(K))>=2
        for r in (1,2,4,32,2**16):
            m=log2((6*K*r+1)*(r+1)**2*r*(2**16*K*r)**2)+4*r*log2(100*K)
            assert m<=(69+7*log2(K))*r
        cases+=1
    return cases

if __name__=='__main__':
    for title,func in [('Paired prefix contractions',prefix_cases),('Literal group recovery',literal_groups),('Variable-size profiles',profiles),('Variable-scale exchange costs',costs),('Optimal orders',all_orders),('Interpolation determinant terms',rank),('Parameter tests',counts)]:
        print(title,func())
