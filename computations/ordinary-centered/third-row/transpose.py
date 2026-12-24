"""Rectangles with transposed tails. Check the two finite dimension products."""
from decimal import Decimal as F,localcontext
from fractions import Fraction as Q
from math import prod
from collections import Counter
from grouped import reference
assert __debug__


def wide(a,w,k):
    return prod(Q(a-i+w,a-i) for i in range(1,k+1))


def tall(a,w,k):
    return prod(Q(a+j-1,a+j-1-w) for j in range(1,k+1))


def small():
    data=Counter()
    for a in range(5,9):
        for w,k in ((3,1),(3,2),(4,2),(4,3)):
            if w+2>a:
                continue
            z,wbar=wide(a,w,k),tall(a,w,k)
            assert z<tall(a,w,k)==wide(a,k,w)
            for sign,p in ((1,z),(-1,wbar)):
                box=prod(Q(a+sign*(j-i),a-1+sign*(j-i)) for i in range(k) for j in range(w))
                assert p==box
                data["dimension products"]+=1
            for B in range(w,(a*(a+1)-w*k)//2+1):
                A=a*(a+1)-B-w*k
                pair=[]
                for g in ((w,)*k,(k,)*w):
                    t=(A,B)+g
                    s=reference(t,a,a+1)
                    u=reference(t,a+1,a)
                    assert s<=u
                    pair.append((s,u))
                (s,u),(v,t)=pair
                data["paired ordinary inputs"]+=1
                if min(s,v)>0:
                    data["both sources positive"]+=1
                    data["larger finite ratio for tall"]+=s*t>v*u
                    data["smaller finite ratio for tall"]+=s*t<v*u
                    data["finite tie"]+=s*t==v*u
    for key in sorted(data):
        print(key,data[key])


def large(p,C,tau):
    a=1<<p
    with localcontext() as ctx:
        ctx.prec=p+25
        B=int(a*a/F(a).ln()**2)
        J=(F(a*a)/B).ln()
        w=int(C*a/J)
        k=int(a*(J+tau)/w)
        D=w*k
        A=a*(a+1)-B-D
        assert 0<k<w<a-2 and A>=B>w
        assert F(0)<=J+tau-F(D)/a<F(w)/a
        assert F(0)<=C*a/J-w<1
        assert D*(w-k)%2==0
        with localcontext() as short:
            short.prec=60
            logs=[]
            for sign,v in ((1,wide(a,w,k)),(-1,tall(a,w,k))):
                b=(F(v.numerator)/v.denominator).ln()
                main=F(D)/a-sign*F(D*(w-k))/(2*a*a)
                bound=F(D*w*w)/(a*a*(a-w))+F(D)/(a-w-1)**2
                assert abs(b-main)<=bound
                logs.append(b-J)
            assert logs[0]<logs[1]
            return J,F(w)/a,F(D)/a-J,*logs,*(max(0,t).exp() if t>0 else F(1) for t in logs)


if __name__=="__main__":
    small()
    print("The following values use the proposed product equivalent, not ordinary traces.")
    print("C tau log2(a) J w/a D/a-J wide_log tall_log wide_ratio tall_ratio")
    for C,tau in ((2,0),(2,2)):
        for p in (64,128,256,512,1024,2048):
            print(C,tau,p,*[format(v,".7g") for v in large(p,C,tau)])
