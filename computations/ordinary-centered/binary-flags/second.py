"""Independent expansion and direct Schur checks for Second.md."""
from primitive import *
from itertools import combinations
from fractions import Fraction
D=(-5,-1,1,2,3)
def L(f,u):
    return f(5*u-6)-sum(f(3*u-6-d) for d in D)+sum(f(u-6-d-e) for d,e in combinations(D,2))
def poly(k):
    return Fraction(21,80)+Fraction(77*(k+1),360)+Fraction(7*(k+1)*(k+2),120)+Fraction((k+1)*(k+2)*(k+3),180)
def residual(n):
    v=n*n-34+18*(-1)**(n//2)+16*(n%6==0)
    assert v>0 and v%48==0
    return v//48
def test():
    W=[1]+[0]*2500
    for d in (1,2,3,5):
        for k in range(d,len(W)):W[k]+=W[k-d]
    terms=([1,-1],[1,-1,0],[1,0,0,0,-1])
    for k in range(-7,len(W)):
        f=poly(k)+sum(Fraction(row[k%len(row)],denom) for row,denom in zip(terms,(16,9,5)))
        assert f==(W[k] if k>=0 else 0)
    for u in range(4,501):
        assert L(lambda k: W[k] if k>=0 else 0,u)==residual(2*u)
        assert L(poly,u)==Fraction(u*u,12)-Fraction(61,120)
        assert [L(lambda k:row[k%len(row)],u) for row in terms]==[6*(-1)**u,3*(u%3==0),-1]
    print('partial fractions and balanced formula checked for 8 <= n <= 1000, n even')
    for n in range(8,16,2):
        b=n+3
        B=(5*b-9)//2
        lam=(B+7,B,2)
        pred=(B+4,B-2,2)
        rect=(B-4,B-4,2)
        U=[F(5,b-1,pred,t,2) for t in (False,True)]
        V=[F(5,b,lam,t,2) for t in (False,True)]
        R=[P(5,n,rect,t) for t in (False,True)]
        assert [i-j for i,j in zip(U,V)]==R and R[1]-R[0]==residual(n)
        print('n',n,'start',pred,U,'end',lam,V,'balanced',rect,R,'G3',-residual(n),flush=True)
if __name__=='__main__':test()
