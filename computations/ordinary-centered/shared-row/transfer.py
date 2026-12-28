"""Alternating sum, string expansion and the occupied difference."""
from collections import Counter
from functools import cache
import sys
sys.path.insert(0,"../common-roots")
from cluster import add, mul, hw, G, wedge
from full import clean

def bracket(j):return ((1 if j>0 else -1),)*abs(j)
def total(terms):
    out=()
    for p,c in terms:
        if p:out=add(out,p,c)
    return clean(out)

def left(n,S,d,R,A):
    return total((mul(bracket(A+k*(S-n+1)),mul(wedge(n-1,k),G(S,R+k))),(-1)**(d-k))
                 for k in range(d+1))

def right(n,S,d,R,A):
    K=A+(S-n+1)*d
    if d==n:
        return mul(bracket(A+n*(S+R+1)),G(S-n,R+n))
    return total((mul(bracket(K-d+j*(n+R+1)),mul(G(n-1-d,d-j),G(S-j,R+d))),1)
                 for j in range(d+1))

def core(v,f,rho,c):
    s=v+f+1+rho
    return left(v+1,s,rho,c-s,-2*v-rho)

def test(v,f,rho,x,y):
    M=v+1
    s=v+f+1+rho
    J=s-M
    a,b=x+s,y+s
    diff=total([(mul(core(v,f,rho,a),G(a,y)),1),
                (mul(core(v,f,rho,b),G(b,x)),-1)])
    K=J*rho-2*v
    terms=[]
    for i in range(1,min(rho,y)+1):
        Z=total([(G(x+i,y-i),1),(G(y+i,x-i),-1)])
        for j in range(rho-i+1):
            A=K-rho+i+j*(M+x+y+1)
            assert A>=0
            out=mul(wedge(M-1,i),mul(G(M-rho-1,rho-i-j),bracket(A)))
            term=mul(out,mul(G(s-i-j,x+y+rho),Z))
            assert min(hw(term).values(),default=0)>=0
            terms.append((term,1))
    assert diff==total(terms),(v,f,rho,x,y)
    return len(terms)

if __name__=="__main__":
    cnt=0
    for n in range(1,9):
        for S in range(n,n+6):
            for d in range(n+1):
                for R in range(-d,7):
                    for A in (-13,0,7):
                        assert left(n,S,d,R,A)==right(n,S,d,R,A)
                        cnt+=1
    print("string identities",cnt)
    counts=Counter()
    for v in range(2,7):
        for f in (2*v-1,2*v+1):
            for rho in range(1,v+1):
                for x in (0,1,2,4,7):
                    for d in (1,2,5):
                        counts["instances"]+=1
                        counts["summands"]+=test(v,f,rho,x,x+d)
    print(sorted(counts.items()))
