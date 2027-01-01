"""Finite signs for Proof.md. Run with assertions enabled."""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'hook-increments'))
from hook_mixed import G, at

assert __debug__


def checked_coefficients():
    # Polynomial comparisons by initial differences on each residue.
    tests = [
        ([2,3,4,5],0,60,1,21,0,-720,1),
        ([1,2,3,4],0,12,5,75,720,720,-1),
        ([1,2,2,3],1,6,10,90,0,-720,1),
    ]
    for degrees,offset,period,A,B,C,D,sign in tests:
        p=[0]*(4*period)
        p[offset]=1
        for d in degrees:
            for k in range(d,len(p)):
                p[k]+=p[k-d]
        for t in range(period):
            seq=[]
            for k in range(t,len(p),period):
                seq.append(sign*(720*p[k]-A*k**3-B*k**2-C*k-D))
            for i in range(4):
                assert seq[0]>=0
                seq=[y-x for x,y in zip(seq,seq[1:])]
        print("restricted series", degrees, period)
    # 720 * (lower estimate minus 2 * upper estimate)
    for c in range(122):
        def gap(x,y):
            w=120+x+y if c<=120 else 53+x+2*y
            l=w+y+c if c<=120 else 2*w+y
            z=l-w
            v=l-2*w
            return (l**3+21*l*l-720-5*z**3-75*z*z-720*z-720
                    +(10*v**3+90*v*v-720 if c>120 else 0)
                    -30*(2*w+6)**2-1440)
        from math import comb
        for i in range(4):
            for j in range(4-i):
                d=sum((-1)**(a+b+i+j)*comb(i,a)*comb(j,b)*gap(a,b)
                      for a in range(i+1) for b in range(j+1))
                assert d>=0
    print("quintic sectors",c+1,"passed")


def finite():
    tested=Counter()
    for j in range(1,26+1):
        for w in range(j+3,120 if j<=5 else 54-j):
            n=w+j-1
            assert j<=5 or n<=52
            A=G(j,w-1)
            B=G(j-1,w)
            tol={}
            for r in range(w-j-1):
                # Coefficients through midpoint for the larger product.
                d=(j+1)*(w-1)+r
                tol[r]=[at(A,k)-at(A,k-w-r) for k in range(d//2+1)]
            for i in range(1,(w-j-1)//2+1):
                g=w-j+1-2*i
                for r in range(g):
                    ell=w-g+1+r
                    shift=g+i-1
                    assert 2*shift==(j+1)*(w-1)+r-(j-1)*w-(ell-1)
                    pp=tol[r]
                    for k in range(len(pp)-shift):
                        assert pp[k+shift]>=at(B,k)-at(B,k-ell),(n,j,g,i,r,k)
                    tested[j]+=1
    print("finite pair comparisons",sum(tested.values()),sorted(tested.items()))


if __name__=="__main__":
    checked_coefficients()
    finite()
