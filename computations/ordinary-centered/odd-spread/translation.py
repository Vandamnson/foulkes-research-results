"""Normalize genuine brackets over Q and interpolate the cleared expression."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from random import Random

coords = []
for s,t in product(range(3),repeat=2):
    for i,j,h in product(range(3+t-s),range(s+1),range(t+1)):
        coords.append((2+t-s-i,i,s-j,j,t-h,h))
zero = (0,0,0,0)
rng = Random(120)
values = {v:Q(rng.randrange(1,60)) for v in coords}


def act(point,terms):
    # exp(parameter*derivation) on the coordinates of a dual point
    for i,j,op,a in terms:
        after = {}
        for v in coords:
            val,k,weight = point[v],list(v),Q(1)
            for r in range(1,v[j]+1):
                weight *= a*k[j]/r
                k[j] -= 1
                if op==1:
                    k[i] += 1
                else:
                    weight *= k[i]
                    k[i] -= 1
                if weight==0:
                    break
                val += weight*point[tuple(k)]
            after[v]=val
        point=after
    return point


def normalize(pt):
    a,c = pt[(2,0)+zero],pt[(0,2)+zero]
    assert pt[(1,1)+zero]==1
    def select(core,j):
        return tuple(core)+tuple(int(i==j) for i in range(2,6))
    def pair(j,k):
        return (1,1)+tuple(int(i in (j,k)) for i in range(2,6))
    AB = []
    for j in (2,3):
        v,w = pt[select((0,1),j)],pt[select((1,0),j)]
        AB.extend([(0,j,1,(c*w-v)/(1-a*c)),(1,j,1,(a*v-w)/(1-a*c))])
    for k in (4,5):
        v,w = pt[select((2,1),k)],pt[select((1,2),k)]
        AB.extend([(0,k,-1,(a*w-2*v)/(4-a*c)),(1,k,-1,(c*v-2*w)/(4-a*c))])
    mid = act(pt,AB)
    C = [(j,k,-1,-mid[pair(j,k)]) for j,k in product((2,3),(4,5))]
    out = act(mid,C)
    assert all(not out[select(i,j)] for i in [(0,1),(1,0)] for j in (2,3))
    assert all(not out[select(i,k)] for i in [(2,1),(1,2)] for k in (4,5))
    assert all(not out[pair(j,k)] for j,k in product((2,3),(4,5)))
    return out


def evaluate(z):
    pt = values.copy()
    pt[(2,0)+zero],pt[(1,1)+zero],pt[(0,2)+zero] = Q(z),Q(1),Q(1)
    norm = normalize(pt)
    if z in (2,3,5):
        moved = act(pt,[(0,3,1,Q(3)),(1,4,-1,Q(-2)),(1,2,1,Q(1,3)),
                        (0,5,-1,Q(2,5)),(2,5,-1,Q(-7))])
        assert normalize(moved)==norm
    # Two sites with both Z and X two-row determinants squared.
    f = 0
    for i,j in product(range(3),repeat=2):
        top = (1,1,2-i,i,2-j,j)
        bottom = (1,1,i,2-i,j,2-j)
        f += (-1)**(i+j)*comb(2,i)*comb(2,j)*norm[top]*norm[bottom]
    return f*(1-z)**2*(4-z)**2


if __name__=='__main__':
    from sympy import interpolate, symbols
    x = symbols('x')
    samples = [(k,evaluate(k)) for k in range(20) if k not in (1,4)]
    f = interpolate(samples[:11],x)
    # Site degree 2+2*2+2*2, with R=1. Check the next seven points.
    assert f.as_poly().degree()<=10 and all(f.subs(x,k)==v for k,v in samples)
    assert f.subs(x,1)*f.subs(x,4)!=0
    print('modes, translated points, samples:',len(coords),3,len(samples))
    print('cleared degree and values at both poles:',
          f.as_poly().degree(),f.subs(x,1),f.subs(x,4))
