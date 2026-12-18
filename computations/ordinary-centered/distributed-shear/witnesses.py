"""Small examples for (7), with upper loss and ordinary coefficients."""
from counts_check import *
from spaces import mult,cap
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'scalar-sites'))
from dimensions import term

def main():
    print('a m nu d f H V previous Z cap-bound S T I_a I_{a+1}')
    for a,m,nu,d,f in ((13,15,(7,2,1,1,1),5,7),(14,15,(8,2,1,1),5,8),(15,16,(8,2,1,1),5,8)):
        b=a+1
        w=nu[0]
        N=a-1
        e=N-d
        g=w-f
        H=1
        J=m-a-1
        v=m-e-(2*H+4+g+g%2)
        assert v>=0 and e>=f
        V=positive(nu,d,e-f,H)[v]
        old=0
        for h in range(N+1):
            grade=J+2+h-2*H-4-w-w%2
            if grade>=0:old+=counts(N,nu,h,H,K)[grade]
        Z=sum(term(nu,0,a,u) for u in range(J+1))
        loss=cap(a,m,nu)
        S,T=mult(a,b,m,nu),mult(b,a,m,nu)
        X,Y=centered(a,(m,)+nu),centered(a+1,(m,)+nu)
        assert T-S>=Y-X-Z>=V-Z>0 and S>0
        assert S<=X and T<=Y and Y-T<=loss<=Z and 2*w>a
        if a==14:
            assert (V,old,Z,S,T)==(11,0,2,92402,93679)
            # Mark the single nonzero x degree, extract h_i separately.
            assert v==1 and e==f and Z==centered(a,nu)
            assert V==sum(positive(r,d-1,0,0)[0] for r in remove(nu))
        print(a,m,nu,d,f,H,V,old,Z,loss,S,T,X,Y)
if __name__=='__main__':main()

