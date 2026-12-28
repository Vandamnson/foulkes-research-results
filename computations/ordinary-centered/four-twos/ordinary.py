"""Extract the original ordinary coefficients before making any row correction."""
from binary import *
import involution
from cutoff import compute,total
from hooks import generator

def equal(a,b,*tag):
    assert not any(add(a,b,-1)),(tag,hw(add(a,b,-1)))

def relation(r,w,J,g):
    M=r+w+3
    s=M+J
    h=s-g
    if J>r:return ()
    if J==0:
        if h>w:return ()
        return prod(B((-1)**(w-h)),B(h-w+1),E(M,h+2))
    if J==1:
        if h>w+1:return ()
        return mul(B((-1)**(w+1-h)),add(prod(B(w+2),E(M+2,h+2)),prod(B(2*M+w+2-2*h),E(M,h)),-1))
    rho=w+2+J
    if h>rho or h<0:return ()
    K=rho*J-2*M+1
    return prod(B((-1)**(rho-h)),B(max(0,K) if h==rho else K-(rho-h)*(J+1)),E(M,h))

def test(r,w,limit):
    nu=(4,)+(3,)*(r-1)+(2,)*w
    M=r+w+3
    L=M-1
    p=sum(nu)
    last=min(limit,p)
    bound=comb(comb(last+3+len(nu),last+2)+last,last+1)
    involution.BITS=bound.bit_length()+10
    involution.B=1<<involution.BITS

    @cache
    def K(n,c):
        if n<L or c<3 or n*c<p+8:return ()
        return involution.direct(n,c,nu)

    @cache
    def P(s,c):
        if c<3:return ()
        q=combine((prod(E(c+1,i),K(s-i,c)),(-1)**i)
                        for i in range(min(c+1,s-L)+1))
        J=s-M
        if r<J<=c:q=add(q,mul(G(J,c-J),B(M*(c-2)+r+2-J)),(-1)**(J-r))
        check(q)
        return q

    count=0
    for e in (1,2):
        for l in range(r):
            equal(K(L+e,r+2-l),compute(e,l,r,w),r,w,e,l)
            count+=1
    for c in range(3,last+3):
        equal(K(L,c),prod(B(r),E(L-1,w),G(L,c-L+w-1)),r,w,L,c)
    rank=0
    adj=0
    for s in range(M,last+1):
        J=s-M
        for g in range(3,s+3):
            a=combine((prod(E(s+1,j),P(s,g-j)),(-1)**j)
                       for j in range(min(g-3,s+1)+1))
            free=add(a,relation(r,w,J,g),-1)
            check(free)
            if J==1 and g==r+2:
                equal(a,total(r,w),r,w,g)
                reserve=prod(B(r+2),E(M,r))
                check(add(a,reserve,-1))
            if g==s-1:equal(free,generator(r,w,s),r,w,s)
            if g>s:assert not any(free)
            rank+=sum(free)
        for x in (0,1):
            a=s+x
            q=add(mul(P(s,a),G(a,x+1)),mul(P(s,a+1),G(a+1,x)),-1)
            check(q)
            adj+=sum(q)
    print("r,w",r,w,"slot checks",count,"last site",last,"free rank",rank,"adjacent gain",adj)
    involution.partial.cache_clear()
    involution.coeff.cache_clear()

if __name__=="__main__":
    for r in range(2,6):
        for w in range(1,5):
            if r+w<=7:test(r,w,11 if r+w<=5 else 10)
