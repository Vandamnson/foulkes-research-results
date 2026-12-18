"""Exact algebra in the close-group calculation over rational numbers."""
from fractions import Fraction as Q
from itertools import permutations
from math import prod
assert __debug__


def delta(x):
    return prod(y-z for i,y in enumerate(x) for z in x[i+1:])


def det(rows):
    b=[r[:] for r in rows]
    acc=Q(1)
    for i in range(len(b)):
        for j in range(i,len(b)):
            if b[j][i]:
                if j!=i: b[j],b[i],acc=b[i],b[j],-acc
                break
        else: return 0
        acc*=b[i][i]
        for j in range(i+1,len(b)):
            coef=b[j][i]/b[i][i]
            b[j]=[a-c*coef for a,c in zip(b[j],b[i])]
    return acc


def hermite(r,t,V):
    p,q=Q(1),V*t
    for j in range(1,r+1):
        p,q=q,V*(t*q-j*p)
    return p


def test():
    sym=gauss=0
    for k in range(2,10):
        H=k*(k-1)//2
        for lam in ((k,)*k,tuple(range(k,0,-1)),tuple((k-j)//2 for j in range(k))):
            shifted=[v+k-1-j for j,v in enumerate(lam)]
            # Algebraic form of (4) before the zero-sum phase change.
            if k<=6:
                for r in (1,2,3):
                    x=[Q(r+j+1,r+j+2) for j in range(k)]
                    total=0
                    for p in permutations(x):
                        total+=prod(1-z/y for j,y in enumerate(p) for z in p[j+1:])*prod(y**(-t) for y,t in zip(p,lam))
                    val=delta(x)*det([[y**(-t) for t in shifted] for y in x])
                    assert total==val
                    sym+=1
            for m in (1,7,10**5):
                t=[Q(v*k-sum(shifted),k*m) for v in shifted]
                assert sum(t)==0 and delta(t)>0
                for V in (Q(1),Q(2,3),Q(7,2)):
                    # Fourier transform of i^H Delta(Y) after factoring
                    # out the common Gaussian transform. Derivative recurrence.
                    P=[[hermite(k-j-1,y,V) for y in t] for j in range(k)]
                    assert det(P)==V**H*delta(t)
                    gauss+=1
    print('Symmetrized Weyl factors:',sym,'Gaussian determinants:',gauss)
    print('Group sizes 2 through 9 for the determinant, including scaled gaps of 1/100000.')


if __name__=='__main__':
    test()
