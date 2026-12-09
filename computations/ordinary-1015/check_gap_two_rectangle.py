"""Independent wreath-product checks of the orthogonal fixed space model."""
from collections import defaultdict
from fractions import Fraction
from math import factorial
from sys import argv

from check_adjacent_rectangle import bigraded_algebra, merge, schur_component
from check_near_rectangle_wreath import class_size, complement_plethysm, parts


def coefficient_basis(r,s,k,reflection):
    n=s+2-r
    weights=list(range(-n,n+1,2))
    if (r,s) in ((1,0),(0,1)):
        weights.remove(-1)
        weights.remove(1)
    if (r,s)==(1,1):
        weights.remove(0)
    if not reflection:
        return [(k*i,1) for i in weights]
    # The reflection exchanges opposite nonzero weights. Its square is 1.
    trace=(len(weights) if k%2==0 else int(0 in weights))
    return [(0,trace)]


def orthogonal_series(cutoff,reflection):
    logarithmic=[defaultdict(Fraction) for _ in range(2*cutoff+1)]
    for s in range(cutoff+1):
        for r in range(min(cutoff,s+2)+1):
            if (r,s)==(0,0):
                continue
            for left in parts(r):
                for right in parts(s):
                    coefficient=Fraction(class_size(left)*class_size(right),
                                         factorial(r)*factorial(s))
                    for k in range(1,cutoff//max(r,s)+1):
                        a,b=tuple(k*i for i in left),tuple(k*i for i in right)
                        for weight,mult in coefficient_basis(r,s,k,reflection):
                            logarithmic[k*(r+s)][a,b,weight]+=(r+s)*coefficient*mult
    values=[{((),(),0): Fraction(1)}]
    for n in range(1,2*cutoff+1):
        layer=defaultdict(Fraction)
        for step in range(1,n+1):
            for (l1,r1,w1),u in logarithmic[step].items():
                for (l2,r2,w2),v in values[n-step].items():
                    if sum(l1)+sum(l2)<=cutoff and sum(r1)+sum(r2)<=cutoff:
                        layer[merge(l1,l2),merge(r1,r2),w1+w2]+=u*v/n
        values.append(layer)
    return [{(l,r):v for (l,r,w),v in layer.items() if w==0} for layer in values]


def check(m,cutoff):
    assert m%2==0 and m>=4*cutoff
    torus=orthogonal_series(cutoff,False)
    reflection=orthogonal_series(cutoff,True)
    source=bigraded_algebra(cutoff,False)
    for c in range(cutoff+1):
        count=0
        for rho in parts(c):
            for delta in parts(c):
                plain=m-2-len(rho)-len(delta)
                if plain<0:
                    continue
                shape=tuple(m+x for x in delta)+(m,)*plain+tuple(m-x for x in reversed(rho))
                s=complement_plethysm(m-2,m,shape)
                t=complement_plethysm(m,m-2,shape)
                assert s==schur_component(source,c,rho,delta)
                predicted=(schur_component(torus,c,rho,delta)+
                           schur_component(reflection,c,rho,delta))
                assert predicted==2*t and t>=s, (shape,s,t,predicted)
                count+=1
        print(f'm={m} cells moved={c} ordinary pairs checked={count}',flush=True)


if __name__=='__main__':
    check(int(argv[1]),int(argv[2]))
