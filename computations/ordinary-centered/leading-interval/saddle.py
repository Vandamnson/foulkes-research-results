"""Numerical check of the shifted exterior saddle against exact shell counts."""
from math import exp, log, log1p, pi, sqrt, prod
from shell import shell, evaluate
assert __debug__


def evaluate_log(sites,x,target):
    objective=-sum(t*u for t,u in zip(x,target))
    gradient=[-t for t in target]
    hess=[[0.0]*4 for _ in target]
    for row in sites:
        v=x[0]+row[1]*x[1]+row[2]*x[2]+row[3]*x[3]
        t=exp(-abs(v))
        objective+=max(v,0)+log1p(t)
        p=(1 if v>=0 else t)/(1+t)
        var=t/(1+t)**2
        for i,r in enumerate(row):
            gradient[i]+=p*r
            for j in range(i+1):
                hess[i][j]+=var*r*row[j]
    return objective,gradient,hess


def solve(A,b):
    # Lower triangle only. Return both the solution and sqrt(det(A)).
    n=len(A)
    L=[[0.0]*n for i in range(n)]
    v=list(b)
    for i in range(n):
        for j in range(i+1):
            rat=A[i][j]-sum(L[i][k]*L[j][k] for k in range(j))
            L[i][j]=sqrt(rat) if j==i else rat/L[j][j]
        v[i]=(v[i]-sum(L[i][k]*v[k] for k in range(i)))/L[i][i]
    for i in reversed(range(n)):
        v[i]=(v[i]-sum(L[k][i]*v[k] for k in range(i+1,n)))/L[i][i]
    return v,prod(L[i][i] for i in range(n))


def trial(L,r,dn,extra,data,core,F):
    n,B,q,u=core
    assert q==u
    exact=evaluate(data,r,r,dn,extra,0,0)
    assert exact>0
    raw=(n+dn,B+extra,q,u)
    target=(n+dn,B+extra,q+0.5,u-0.5)
    sites=[(1,i,j,k) for i in range(F+1) for j in range(F-i+1)
           for k in range(F-i-j+1)]
    x=(L-0.5,-1.0,-r,-r)
    # At any equal radii the unshifted within-pair factor is zero.
    for iteration in range(35):
        value,grad,hess=evaluate_log(sites,x,target)
        step,root=solve(hess,grad)
        if max(map(abs,grad))<1e-7:
            break
        # Bound the length of the step to cope with a steep initial tilt.
        d=max(1,max(map(abs,step))/3)
        x=tuple(a-b/d for a,b in zip(x,step))
    else:
        raise AssertionError((L,dn,extra,grad))
    assert x[0]>0>x[1]>x[2]>x[3]
    radii=(0,)+x[1:]
    delta=prod(1-exp(y-z) for i,z in enumerate(radii) for y in radii[i+1:])
    value+=sum(a*(u-v) for a,u,v in zip(x,target,raw))
    estimate=exp(value-log(root)+log(delta)-2*log(2*pi))
    return exact/estimate,x[0]


def main():
    count=0
    for L,r in ((6,3),(10,4),(14,4),(16,5)):
        data,core,F=shell(L,r,r,4*L)
        for dn in (0,1):
            ratio,w=trial(L,r,dn,2*L,data,core,F)
            print("level",L,"extra site",dn,"w",f"{w:.4f}","exact / Gaussian",f"{ratio:.5f}")
            count+=1
    print("stationary points at shifted ties",count)


if __name__=="__main__":
    main()
