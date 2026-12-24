"""Exact progression Gram matrices in the changed count coordinate."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
assert __debug__


def check(mat,lower):
    # LDL test after subtracting a direction-dependent diagonal.
    n=len(mat)
    for i in range(n):
        mat[i][i]-=lower[i]
    for k in range(n):
        pivot=mat[k][k]
        assert pivot>0
        for i in range(k+1,n):
            scale=mat[i][k]/pivot
            for j in range(k+1,n):
                mat[i][j]-=scale*mat[k][j]


def gram(v,beta,stats):
    m=len(v)
    t=len(beta)
    dim=2+t+m
    best=tuple(int(vj>0) for vj in v)
    prob=[Q(1,1+2**abs(vj)) for vj in v]
    side=[1-2*i for i in best]
    signed=[p*d for p,d in zip(prob,side)]
    axes=[(1,)+(0,)*(t-1)]
    for i in range(t):
        axes.append(tuple(j+(i==k) for k,j in enumerate(axes[0])))
    # Average over all bits at product fugacities. Three consecutive exponents.
    # The first unit on axis three is divided out of every weight.
    mat=[[Q() for _ in range(dim)] for _ in range(dim)]
    for j,ex in product((2,3,4),axes):
        mass=Q(2)**(2-j+beta[0]-sum(k*x for k,x in zip(beta,ex)))
        vec=(1,j,*ex,*signed)
        for i in range(dim):
            for k in range(dim):
                mat[i][k]+=mass*vec[i]*vec[k]
        for i,p in enumerate(prob,2+t):
            mat[i][i]+=mass*p*(1-p)
    if m<=8:
        direct=[[0]*dim for _ in range(dim)]
        A=prod(1+2**abs(vj) for vj in v)
        for bits in product((0,1),repeat=m):
            z=Q(2**sum(abs(vj) for vj,b,h in zip(v,bits,best) if h==b),A)
            for j,ex in product((2,3,4),axes):
                mass=z*Q(2)**(2-j+beta[0]-sum(k*x for k,x in zip(beta,ex)))
                vec=(1,j,*ex,*(i-k for i,k in zip(bits,best)))
                for i,x in enumerate(vec):
                    if x:
                        for k,y in enumerate(vec):
                            if y:
                                direct[i][k]+=mass*x*y
        assert mat==direct
        stats["direct comparisons"]+=1
    high=[i for i,u in enumerate(v) if abs(u)>=8]
    overlap=prod(1-prob[i] for i in high)
    assert overlap>=1-sum(prob[i] for i in high)
    assert overlap>=Q(1,2)
    lower=[1,1]+[Q(1,2**b) for b in beta]+prob
    check(mat,[Q(v,1000*dim**2) for v in lower])
    stats["strict matrix bounds"]+=1
    stats["largest dimension"]=max(dim,stats["largest dimension"])


if __name__=="__main__":
    stats=Counter()
    for m,ex,beta in product((0,2,4,7,15,31,63),(0,2,12),
                             ((1,),(2,3,12),(1,8,12,15))):
        v=tuple((-1)**j*(ex+(3*j)%11) for j in range(m))
        gram(v,beta,stats)
    for k,v in sorted(stats.items()):
        print(k,v)
