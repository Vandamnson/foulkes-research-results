"""Pieri dimensions for the target restriction."""
from itertools import product
from boundary import pleth,centered

def calc(a,b,mu):
    B,*nu=mu
    A=a*b-sum(mu)
    n=(A,)+mu
    m=(A-a,)+mu
    S=pleth(a,b,n,0)
    T=pleth(b,a,n,0)
    s=S-(pleth(a,b-1,m,0) if A-a>=B else 0)
    t=T-(pleth(b-1,a,m,0) if A-a>=B else 0)
    X=Y=0
    for r in product(*(range(y,x+1) for x,y in zip(mu,mu[1:]+(0,)))):
        if sum(r)+b!=sum(mu):continue
        z=(A,)+tuple(i for i in r if i)
        X+=pleth(a-1,b,z,0)
        Y+=pleth(b,a-1,z,0)
    return s,X,Y,t

for a,b,lam,w in [
    (5,5,(13,6,3,3),(1,1,2,1)),
    (5,6,(14,8,3,3,2),(0,0,4,3)),
    (6,6,(18,7,4,3,2,2),(1,1,5,2)),
    (6,7,(22,10,3,3,2,2),(1,1,16,15))]:
    r=calc(a,b,lam[1:])
    assert lam[0]-lam[1]>=a-1 and lam[1]+lam[2]<2*b and sum(lam)==a*b
    assert r==w and r[0]==r[1]==centered(a-1,lam[1]-b,lam[2:])
    assert r[2]>r[3]>=r[0]
    print(a,b,lam,'source increment, unrestricted, derivative target, target increment',*r)
