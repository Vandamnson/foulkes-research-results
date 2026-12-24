"""Three equal later rows. Exact exterior coefficients and a numerical saddle diagnostic."""
from collections import Counter
from itertools import permutations
from math import exp,expm1,log,log1p,pi,prod,sqrt
assert __debug__


def vectors(n,budget):
    if n==0:
        yield ()
        return
    for i in range(budget+1):
        for rest in vectors(n-1,budget-i):
            yield (i,)+rest


def counts(L,r,F):
    # Occupy all sites with i+r(j+k+l)<L. Sort excitation costs backwards.
    rows=[]
    base=[0]*5
    limit=4*L
    changes=[]
    for v in vectors(4,F):
        rows.append((1,)+v)
        energy=2*(v[0]+r*sum(v[1:]))-2*L+1
        s=1 if energy>0 else -1
        if s<0:
            for j,x in enumerate(rows[-1]):
                base[j]+=x
        if abs(energy)<=limit:
            changes.append((abs(energy),s,*(s*x for x in v[1:])))
    table=[Counter() for _ in range(limit+1)]
    table[0][(0,)*4]=1
    for cost,t,x,y,z in sorted(changes,reverse=True):
        for u in range(limit,cost-1,-1):
            add=table[u]
            for (a,b,c,d),m in table[u-cost].items():
                add[a+t,b+x,c+y,d+z]+=m
    def raw(dn,i,j,k,l):
        u=2*(i+r*(j+k+l))-(2*L-1)*dn
        assert u<=limit
        return table[u][dn,j,k,l] if u>=0 else 0
    def highest(dn,*v):
        total=0
        for p in permutations(range(5)):
            sign=(-1)**sum(i>j for h,i in enumerate(p) for j in p[h+1:])
            total+=sign*raw(dn,*(x+p[i]-i for i,x in enumerate(v,1)))
        return total
    assert highest(0,0,0,0,0)==1
    return rows,base,raw,highest


def minimize(rows,target,L,r):
    # Untransformed log variables. The determinant includes the angular Jacobian.
    point=[L-.5,-1.,-r,-r,-r]
    for _ in range(55):
        M=[[0.]*5 for i in range(5)]
        g=[-x for x in target]
        value=sum(x*y for x,y in zip(g,point))
        for v in rows:
            f=sum(x*y for x,y in zip(v,point))
            e=exp(-abs(f))
            a=(1 if f>=0 else e)/(1+e)
            value+=max(0,f)+log1p(e)
            for i,b in enumerate(v):
                g[i]+=a*b
                if b:
                    c=b*e/(1+e)**2
                    for j in range(i+1):
                        M[i][j]+=c*v[j]
        step=g.copy()
        for i in range(5):
            for j in range(i+1):
                x=M[i][j]-sum(M[i][l]*M[j][l] for l in range(j))
                M[i][j]=sqrt(x) if i==j else x/M[j][j]
            step[i]=(step[i]-sum(M[i][l]*step[l] for l in range(i)))/M[i][i]
        if max(map(abs,g))<1e-8:
            return point,value,sum(log(M[i][i]) for i in range(5))
        for i in reversed(range(5)):
            step[i]=(step[i]-sum(M[l][i]*step[l] for l in range(i+1,5)))/M[i][i]
        scale=max(1,max(map(abs,step))/2)
        point=[x-y/scale for x,y in zip(point,step)]
    raise ArithmeticError(target)


def test(L):
    r=(3*L+4)//5
    rows,base,raw,highest=counts(L,r,L+2)
    n,B,a,b,c=base
    assert a==b==c and a>=2
    result=[]
    for dn in (0,1):
        v=[n+dn,B+2*L,a,b,c]
        shifted=[n+dn,B+2*L,a+1,b,c-1]
        exact=highest(dn,2*L,0,0,0)
        assert 0<exact<raw(dn,2*L,0,0,0)
        unshifted,_,_=minimize(rows,v,L,r)
        assert max(unshifted[2:])-min(unshifted[2:])<1e-7
        point,phi,logdet=minimize(rows,shifted,L,r)
        odds=[0]+point[1:]
        assert all(x>y for x,y in zip(odds,odds[1:]))
        logdelta=sum(log(-expm1(y-x)) for i,x in enumerate(odds) for y in odds[i+1:])
        # Replace the shifted linear term by the original integer target.
        logest=phi+point[2]-point[4]+logdelta-2.5*log(2*pi)-logdet
        result.append((exact,exp(log(exact)-logest)))
    print("level",L,"base",tuple(base),"exact",result[0][0],result[1][0],
          "exact / Gaussian",*(format(x[1],".5f") for x in result))
    assert result[0][0]>result[1][0]


if __name__=="__main__":
    for level in (6,8,10,12,15):
        test(level)
