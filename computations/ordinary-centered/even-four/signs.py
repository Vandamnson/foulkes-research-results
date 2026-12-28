"""Binary signs. See Neighbor.md for the infinite ranges."""
import sys
sys.path.insert(0,"../four-twos")
from binary import *

def W(i,k,d):
    n=k+i
    N=n+d-1
    if k<=1:return ()
    if k==2:return prod(B(3),G(2,N+1))
    return prod(B(k*(N+3)-2*n+3),E(n,i))

def P(i,k,d):
    n=k+i
    N=n+d-1
    return add(W(i,k,d),prod(B(3),add(prod(B(n-1),E(n-3,i),G(k,N)),
                                         prod(E(n-2,i),G(k,N+1)),-1)))

def C(i,k,d):
    n=k+i
    N=n+d-1
    return add(add(prod(B(3),E(n-1,i),G(k+1,N)),
                   prod(B(d+2),W(i,k,d)),-1),W(i+1,k-1,d),-1)

def ideal(i,k,d):
    n=k+i
    N=n+d-1
    return add(prod(E(n-2,i),G(k,N+1)),prod(B(k*(N+3)-2*n+1),E(n,i)),-1)

def losses(f):
    # For each string U_e with a negative output record the largest such output.
    d=len(f)-1
    assert min(f)>=0
    out={}
    for e in range(d):
        for j in range(e+1,(d+e)//2+1):
            if f[j]<f[j-e-1]:
                out[e]=d+e-2*j
                break
    return out

def earlier():
    count=direct=0
    for m in range(5,44,2):
        for X in range(2,(m+1)//2):
            for i in range(1,X):
                f=T(i,X,m-X)
                loss=losses(f)
                if not loss:continue
                t=len(f)-1
                for k in range(5,26):
                    count+=1
                    if i==1 and not any(e in loss for e in range(k-4,k-1)):continue
                    if k*(m+k-2)-2*i>t+max(loss.values()):continue
                    direct+=1
                    check(mul(ideal(i,k,m-2),f))
    print("ideal tests",count,"direct products",direct)

def small():
    last=first=line=0
    for d in range(3,44,2):
        for x in range(1,(d+1)//2):
            if x>=2:
                f=T(1,x,d-x)
                check(mul(B(4),f))
                check(mul(P(1,4,d-2),f))
                line+=1
            for k in range(4,12):
                check(mul(C(1,k,d),T(1,x,d-x)))
                first+=1
            for i in range(4,x+1):
                check(mul(C(i,1,d),T(i,x,d-x)))
                last+=1
    print("first C",first,"first P",line,"last C",last)

def quintic():
    # After multiplying the Gaussian by [3] and taking differences of weights.
    F=[1]+[0]*400
    for j in (1,2,4,5):
        for b in range(j,len(F)):F[b]+=F[b-j]
    def coeff(N,l):
        return F[l]-sum(F[l-N-j] for j in range(1,6) if l>=N+j)
    def val(a,b):
        N=a+b+4
        l=N+1+a
        return coeff(N,l)-(l+3)//2
    count=0
    for a in range(24):
        for b in range(20):
            f=differences({(s,t):val(a+20*s,b+20*t)
                           for s in range(1 if a<4 else 5) for t in range(5)})
            assert min(f.values())>=0
            assert all(x==0 for j,x in f.items() if sum(j)>3)
            count+=1
    for N in range(5,31):
        v=prod(B(3),G(5,N))
        for l in range(N+1,2*N-2):
            assert coeff(N,l)==v[l]-v[l-1]
    print("quintic progressions",count)

if __name__=="__main__":
    quintic()
    earlier()
    small()
