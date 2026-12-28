"""Independent series checks for the site shift and the common-root calculation."""
import sys
sys.path.insert(0,"../end-twos")
from algebra import G, hw, total, prod, bracket as B, E, genuine, comparison, D

def A(r,Q,j):
    return prod(E(r+Q,j),G(r,Q-j-1))

def hooks(M,t,x,y):
    r=M-t-1
    return total([(A(r,x+y,y-t-1),1),(A(r,x+y,x-t-1),-1)])

def local(M,t,x,y):
    Q=x+y
    L=M+1+Q
    root=total((prod(B(t+2-j),E(M,j),D(M,j-1,x,y)),(-1)**(t+1-j))
               for j in range(t+2))
    answer=comparison(M-t-2,t,1,x,y)
    assert answer==prod(B(L),root),(M,t,x,y)
    seq=[]
    rest=[]
    for i in range(1,min(y,M)+1):
        T=total([(E(Q,x+i),1),(E(Q,x-i),-1)])
        if i<=t:
            W=total((prod(B(t+2-j),E(M,j),G(M-i,Q+j-1),E(j-1,i) if j else (1,)),
                     (-1)**(t+1-j+(i if j==0 else 0))) for j in range(t+2))
            genuine(W)
            if i==1:
                f=hw(W)
                assert f.get(2,0)>=f.get(0,0)
            g=prod(W,T)
            genuine(prod(B(L),g))
            seq.append((g,1))
        else:
            rest.append((prod(G(M-i,Q-1),T),(-1)**(i-t-1)))
    H=hooks(M,t,x,y)
    assert total(rest)==H
    genuine(prod(B(L),H))
    assert total(seq+[(prod(B(t+2),H),1)])==root
    genuine(answer)

def larger():
    n=0
    for t in (0,1,2,5,7):
        for x in (t+1,t+2,t+5):
            for d in (1,3,2*t+1,2*t+3,2*t-1):
                if d<=0:continue
                for r in (2,3,6):
                    M=t+r+1
                    Q=2*x+d
                    a=min(x+t-1,x+d-t-1)
                    j=x+d-t-1
                    if a<j:
                        H,W,m=x+t+r+1,x+d-t+r+1,r+1
                        assert total([(A(r,Q,j),1),(A(r,Q,a),-1)])==total([
                            (prod(G(W,H-m),G(m,W-m-1)),1),
                            (prod(G(H,W-m),G(m,H-m-1)),-1)])
                    genuine(prod(B(M+1+Q),hooks(M,t,x,x+d)))
                    n+=1
    return n

if __name__=="__main__":
    count=0
    for v in (1,2,4):
        for t in range(2,7):
            for x in range(0,9):
                for d in (1,3,5):
                    local(v+t+2,t,x,x+d)
                    count+=1
    print("site decompositions",count,"additional hook tests",larger())
