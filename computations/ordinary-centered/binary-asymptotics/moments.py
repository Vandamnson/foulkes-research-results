"""Shift moments with exact weights at z=1 in the collapsed formula."""
from fractions import Fraction as Q
from math import comb,prod
from collapse import pieces


def weights(a,b,m,n):
    count=0
    total=first=second=width=absolute=Q(0)
    low=high=0
    for _,C,rects,num,den in pieces(a,b,m,n):
        mass=Q(prod(num),prod(den))*prod(comb(i+j,i) for i,j in rects)
        # Four times the variance of a Gaussian rectangle (weight step two).
        triple=sum(i*j*(i+j+1) for i,j in rects)
        total+=mass
        first+=C*mass
        second+=C*C*mass
        width+=triple*mass
        absolute+=abs(C)*mass
        low=min(low,C)
        high=max(high,C)
        count+=1
    assert total>0 and total.denominator==1 and first==0
    assert absolute<=2*total*(-low)
    return count,low,high,absolute/total,3*second/width


def show(q):
    whole,fraction=divmod((10**6*q.numerator)//q.denominator,10**6)
    return '%d.%06d'%(whole,fraction)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    print('a b m n pieces min_C max_C mean_abs_C shift_to_rectangle_variance')
    for a,b,m,n in [(100,102,98,98),(100,102,98,60),(20,23,17,6),(50,53,47,10),(100,103,97,20),(200,203,197,40),
                    (400,403,397,80),(50,68,33,20),(100,136,66,40),(150,204,99,60),
                    (100,136,66,8),(200,272,132,12),(400,544,264,16)]:
        c,i,j,t,r=weights(a,b,m,n)
        print(a,b,m,n,c,i,j,show(t),show(r),flush=True)

