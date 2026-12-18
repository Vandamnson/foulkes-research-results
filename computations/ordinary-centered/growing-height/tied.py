"""Numerical diagnostic for the joint Gaussian and the Vandermonde at two tied rows.
The actual coefficients use integer arithmetic, the estimate uses only math.
"""
from math import exp,log,pi,fsum
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'singleton-count'))
from increments import coef
assert __debug__


def cumulative(F,l):
    A=[row.copy() for row in F]
    n=len(F)
    for i in range(l,n):
        ai,at=A[i],A[i-l]
        for j in range(n):
            ai[j]+=at[j]
    for row in A:
        for j in range(l,n):
            row[j]+=row[j-l]
    return A


def tied_table(choices):
    # v F_v=sum_{l=1}^v (1/((1-X^l)(1-Y^l))-1-X^l-Y^l) F_{v-l}.
    size=max(m for m,v in choices)+2
    zero=[[0]*size for _ in range(size)]
    F=[[row.copy() for row in zero]]
    F[0][0][0]=1
    out={}
    for v in range(1,max(v for m,v in choices)+1):
        D=[row.copy() for row in zero]
        for l in range(1,v+1):
            old=F[v-l]
            A=cumulative(old,l)
            for i,row in enumerate(D):
                p,q,up=A[i],old[i],old[i-l] if i>=l else zero[0]
                for j in range(size):
                    row[j]+=p[j]-q[j]-up[j]-(q[j-l] if j>=l else 0)
        for row in D:
            for j,q in enumerate(row):
                row[j],rem=divmod(q,v)
                assert rem==0
        F.append(D)
        for m,w in choices:
            if w!=v: continue
            def coeff(i,j):
                return D[i][j]-D[i-1][j]-D[i][j-1]+D[i-1][j-1]
            out[m,v]=coeff(m,m)-coeff(m+1,m-1)
            if m<=24:
                assert out[m,v]==coef((m,m),2,2*m,v)
    return out


def stats(logs):
    z,x,y=map(exp,logs)
    assert max(x,y,z)<1
    lag=[]
    for l in range(1,4001):
        u,v,r=x**l,y**l,z**l
        i,j=u/(1-u),v/(1-v)
        A=(1+i)*(1+j)
        c=r*(A-1-u-v)
        e,f=r*(A*i-u),r*(A*j-v)
        ia,ij,ja=r*(A*(i+2*i*i)-u),r*A*i*j,r*(A*(j+2*j*j)-v)
        lag.append((c/l,c,e,f,l*c,l*e,l*f,l*ia,l*ij,l*ja))
        if (max(u,v)**2*r)*l<1.e-29: break
    else:
        raise ArithmeticError('unexpectedly slow series')
    F,g,s,t,A,B,C,D,E,G=map(fsum,zip(*lag))
    return F,(g,s,t),((A,B,C),(B,D,E),(C,E,G))


def determinant(H):
    (a,b,c),(d,e,f),(g,h,i)=H
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def solve(m,v):
    goal=(v,m+1,m)
    logs=[log(.33),-log(1+v/(m+1)),-log(1+v/m)]
    def err(L):
        return [a-b for a,b in zip(stats(L)[1],goal)]
    for step in range(70):
        F,means,H=stats(logs)
        e=err(logs)
        if max(map(abs,e))<1.e-10:break
        def col(i):
            return [[x if j!=i else e[k] for j,x in enumerate(row)]
                    for k,row in enumerate(H)]
        move=[determinant(col(i))/determinant(H) for i in range(3)]
        scale=1.
        while True:
            nxt=[x-scale*y for x,y in zip(logs,move)]
            if max(nxt)<-1.e-8 and sum(y*y for y in err(nxt))<sum(y*y for y in e):
                break
            scale*=.5
            assert scale>1.e-11,(m,v,logs,e,move)
        logs=nxt
    else:
        raise ArithmeticError('Newton did not converge')
    z,x,y=map(exp,logs)
    assert x>y
    lp=F-fsum(u*j for u,j in zip(logs,goal))+log((x-y)*(1-x)*(1-y))
    return lp-1.5*log(2*pi)-.5*log(determinant(H)),z,(x-y)


if __name__=='__main__':
    cases=[(m,round(.7*m**(2/3))) for m in (12,24,48,96,144,192)]
    center={pair:solve(*pair) for pair in cases}
    exact=tied_table(cases)
    print('m v  exact  z  separation  estimate/exact')
    for pair in cases:
        lp,z,gap=center[pair]
        ratio=exp(lp-log(exact[pair]))
        print(*pair,exact[pair],format(z,'.6f'),format(gap,'.7f'),format(ratio,'.6f'),flush=True)

