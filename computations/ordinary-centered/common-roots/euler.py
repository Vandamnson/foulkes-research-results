"""Verify the common-root identity including negative twists and actual module series."""
from cluster import G, add, mul, hw, wedge
from weights import project
from full import clean, includes
from functools import cache
from collections import Counter


def euler(n,t):
    if t>=0: return G(n,t)
    if -n<=t: return ()
    return tuple((-1)**n*x for x in G(n,-n-1-t))


def product(x,y,z):
    return mul(mul(x,y),z)


def check_free():
    count=negative=0
    for n in range(1,9):
        for v in range(0,6):
            for w in range(0,7):
                for p in range(-n-4,v+5):
                    rhs=()
                    for i in range(min(n,w)+1):
                        rhs=add(rhs,product(euler(n-i,p+w),euler(i,p-v-i),G(v+i,w-i)))
                    assert clean(rhs)==clean(mul(euler(n,p),G(n+v,w)))
                    count+=1
                    negative+=int(p<0)
    print('free Euler identities',count,'including negative p',negative)


def check_module(a,d,r,defect,h,u):
    # Hilbert numerator of the truncation at c0 = r + M_n.
    n=a-u
    k=u+d
    b=a+d
    c0=r*(h-u+1)+sum(defect)
    assert c0<=a-2*u
    @cache
    def P(c):
        return project(n,c,r,defect,h-u)
    numer={}
    for t in range(c0,min(c0+n,a+k)+1):
        coeff=()
        for j in range(t-c0+1):
            coeff=add(coeff,mul(P(t-j),wedge(n,j)),(-1)**j)
        coeff=clean(coeff)
        # Since the truncation has a linear resolution its numerator
        # alternates genuine characters.
        assert all(((-1)**(t-c0))*z>0 for z in hw(coeff).values())
        if coeff:numer[t]=coeff
    upper=lower=()
    strata=[]
    for i in range(min(k,n,a-u-c0)+1):
        z=()
        for t,factor in numer.items():
            z=add(z,product(factor,euler(n-i,a+k-t),euler(i,a-u-i-t)))
        z=clean(z)
        assert all(x>0 for x in hw(z).values())
        strata.append(sum(z))
        if i<=u:
            right=mul(z,G(k+i,u-i))
            upper=add(upper,right)
        left=mul(z,G(u+i,k-i))
        lower=add(lower,left)
        if i<=u: assert includes(left,right)
    assert clean(upper)==clean(mul(P(b),G(n+k,u)))
    assert includes(mul(P(a),G(n+u,k)),lower)
    print('a d r defect h u',a,d,r,defect,h,u,'resolution terms',len(numer),'Z dimensions',*strata,flush=True)


if __name__=='__main__':
    check_free()
    for args in [(8,1,2,(),2,2),(8,2,2,(),2,1),(10,2,2,(),3,2),
                 (12,2,4,(),2,1),(16,1,4,(),3,3),(17,2,4,(1,),3,2)]:
        check_module(*args)

