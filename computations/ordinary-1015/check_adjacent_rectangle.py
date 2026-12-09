"""Check the two-alphabet theorem by independent ordinary wreath-product characters."""

from collections import defaultdict
from fractions import Fraction
from math import factorial
from sys import argv

from check_near_rectangle_wreath import character, class_size, complement_plethysm, parts


def merge(first,second):
    return tuple(sorted(first+second,reverse=True))


def bigraded_algebra(cutoff,target):
    logarithmic = [defaultdict(Fraction) for _ in range(2*cutoff+1)]
    for s in range(cutoff+1):
        for r in range(min(cutoff,s+1)+1):
            if (s<=1 and r<=1) or (not target and r!=s):
                continue
            for left in parts(r):
                for right in parts(s):
                    coefficient = Fraction(class_size(left)*class_size(right),
                                           factorial(r)*factorial(s))
                    for k in range(1,cutoff//max(r,s)+1):
                        a,b = tuple(k*i for i in left),tuple(k*i for i in right)
                        logarithmic[k*(r+s)][a,b] += (r+s)*coefficient
    values=[{((),()): Fraction(1)}]
    for n in range(1,2*cutoff+1):
        layer=defaultdict(Fraction)
        for step in range(1,n+1):
            for (l1,r1),u in logarithmic[step].items():
                for (l2,r2),v in values[n-step].items():
                    if sum(l1)+sum(l2)<=cutoff and sum(r1)+sum(r2)<=cutoff:
                        layer[merge(l1,l2),merge(r1,r2)] += u*v/n
        values.append(layer)
    return values


def schur_component(algebra,c,rho,delta):
    left=tuple(x+i for i,x in enumerate(reversed(rho)))
    right=tuple(x+i for i,x in enumerate(reversed(delta)))
    value=sum(w*character(left,p)*character(right,q)
              for (p,q),w in algebra[2*c].items() if sum(p)==c)
    assert value.denominator==1
    return int(value)


def check(m,cutoff):
    source=bigraded_algebra(cutoff,False)
    target=bigraded_algebra(cutoff,True)
    for c in range(cutoff+1):
        checked=0
        for rho in parts(c):
            for delta in parts(c):
                plain=m-1-len(rho)-len(delta)
                if plain<0 or (rho and rho[0]>m):
                    continue
                shape=tuple(m+x for x in delta)+(m,)*plain+tuple(m-x for x in reversed(rho))
                s=complement_plethysm(m-1,m,shape)
                t=complement_plethysm(m,m-1,shape)
                if m%2==0:
                    if c+(rho[0] if rho else 0)>m:
                        continue
                    assert (s,t)==(schur_component(source,c,rho,delta),
                                   schur_component(target,c,rho,delta)), (shape,s,t)
                else:
                    assert c+3<=m and s==0
                assert s<=t
                checked+=1
        print(f'm={m} cells moved={c} ordinary pairs checked={checked}',flush=True)


if __name__=='__main__':
    check(int(argv[1]),int(argv[2]))
