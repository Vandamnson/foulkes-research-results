"""Verify both error orders with exact Laurent polynomials and ordinary Jacobi-Trudi."""
from collections import defaultdict
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import parts

assert __debug__
# Keys record z and q degrees, respectively. A dictionary stores nonzero terms.
one = {(0,0):1}


def add(P, Q, sign=1, dz=0, dq=0):
    T = dict(P)
    for (i,j),v in Q.items():
        k = (i+dz,j+dq)
        T[k] = T.get(k,0)+sign*v
        if not T[k]:
            del T[k]
    return T


def mul(P,Q):
    T=defaultdict(int)
    for (i,j),v in P.items():
        for (a,b),w in Q.items():
            T[i+a,j+b]+=v*w
    return {k:v for k,v in T.items() if v}


def product(start,end):
    P = one
    for i in range(start,end+1):
        P = add(P,P,-1,1,i)
    return P


def valuation(P):
    return min((j for _,j in P),default=float("inf"))


def strip(tau):
    return tuple(v-1 for v in tau if v>=2)


def tests(f,limit):
    # Complete functions by multiplication of their generating series.
    H = [one]+[{} for i in range(limit)]
    for v in range(f):
        for j in range(1,limit+1):
            H[j]=add(H[j],H[j-1],dz=1,dq=v)

    @cache
    def complete(j,negative):
        if j<0:
            return {}
        if not negative:
            return H[j]
        return add(complete(j,negative[:-1]),complete(j-1,negative[:-1]),-1,0,negative[-1])

    @cache
    def det(shifted,columns,negative):
        if not shifted:
            return one
        out={}
        for i,c in enumerate(columns):
            level=shifted[0]+c
            if level<0:
                continue
            minor=det(shifted[1:],columns[:i]+columns[i+1:],negative)
            out=add(out,mul(complete(level,negative),minor),(-1)**i)
        return out

    def schur(shape,negative):
        return det(tuple(t-i for i,t in enumerate(shape)),tuple(range(len(shape))),negative)

    left=product(1,f)
    right=product(0,f-1)
    both=mul(left,right)
    total1=exact1=sharp1=total2=exact2=sharp2=0
    for k in range(1,limit+1):
        for tau in parts(k):
            sigma=strip(tau)
            l,h=len(tau),len(sigma)
            S=schur(tau,(0,-1))
            target=add(S,S,-1,0,1)
            first=add({},mul(left,schur(sigma,(0,))),(-1)**l,0,-l)
            first=add(first,mul(right,schur(sigma,(-1,))),(-1)**(l+1),0,1)
            theta=strip(strip(sigma))
            g=len(strip(sigma))
            n3=sum(i*x for i,x in enumerate(theta))
            error=add(target,first,-1)
            v=valuation(error)
            order=(l+2)*(l+1)//2+1-h+n3
            if f>=l+2:
                assert v==order,(tau,f,v,order)
                zmin=min(i for i,j in error if j==v)
                assert zmin==l+2+sum(theta)
                assert error[zmin,v]==(-1)**(h+g)
            else:
                assert not error
            total1+=1
            sharp1+=v==order
            exact1+=v==float("inf")
            if not h:
                continue
            T=mul(both,schur(strip(sigma),()))
            second=add({},T,(-1)**(l+h),0,-l)
            second=add(second,T,(-1)**(l+h+1),0,1-h)
            error=add(target,second,-1)
            v=valuation(error)
            order=(h+1)*h//2-l+n3
            if f>=h+1:
                assert v==order,(tau,f,v,order)
                zmin=min(i for i,j in error if j==v)
                assert zmin==h+1+sum(theta)
                assert error[zmin,v]==(-1)**(l+g)
            else:
                assert not error
            total2+=1
            sharp2+=v==order
            exact2+=v==float("inf")
    return total1,exact1,sharp1,total2,exact2,sharp2


if __name__=="__main__":
    print("f one exact sharp two exact sharp")
    rows=[]
    for f in range(1,11):
        result=tests(f,11)
        print(f,*result,flush=True)
        rows.append(result)
    print("total",*(sum(col) for col in zip(*rows)))
