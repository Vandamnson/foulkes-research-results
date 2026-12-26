"""Direct Gram computation for the binary isotypic projection."""
from fractions import Fraction as F
from math import comb


def multiply(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            C[i+j]+=a*b
    return C


def projected(poly,d):
    return sum(F((-1)**j*x,comb(d+j+1,j)) for j,x in enumerate(poly))


def eigen(M,e,d):
    P=[1]
    for _ in range(e): P=multiply(P,[1,2])
    for _ in range(M-1): P=multiply(P,[1,4,3])
    a=projected(multiply(P,[1,4,3]),d)
    b=projected([0,0]+[3*x for x in P],d)
    return a+M*b,a-b


if __name__=="__main__":
    for M in range(3,11):
        zeros=[]
        for e in range(7):
            for d in range(3):
                g=eigen(M,e,d)
                assert min(g)>=0
                if 2*M+e+d+1>=15: assert min(g)>0
                if min(g)==0: zeros.append((e,d))
        expected={3:[(0,0),(1,0)],4:[(0,0)]}
        assert zeros==expected.get(M,[])
        print("M",M,"singular (e,delta)",zeros)
    for M in range(5,51):
        for e in range(7):
            for d in range(3):
                if M>=e+5:
                    assert min(eigen(M,e,d))>0
    print("general range through M=50, e=0..6, delta=0..2")
