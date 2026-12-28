"""The two small sizes of the exterior factor and direct small gap checks."""
import sys
sys.path.insert(0,"../root-contraction")
from cluster import G, mul, add, hw
from involution import direct

def check(p):
    assert min(hw(p).values(),default=0)>=0

def products():
    basic=longer=0
    for D in range(3,44,2):
        for x in range(1,D//2+1):
            y=D-x
            for i in range(1,min(x,3)+1):
                T=add(G(x+i,y-i),G(x-i,y+i),-1)
                check(mul(G(i,4-i),T))
                basic+=1
                if i==2:
                    check(mul(G(2,1),T))
                    basic+=1
                if i==1:
                    V=mul(G(2,1),T)
                    assert min(V)>=0 and min(T)>=0
                    for j in range(2,len(T),2):
                        assert all(T[k]>=T[k-j] for k in range(j,(len(T)+j)//2))
                    check(mul((1,1),T))
                    basic+=1
                    if min(hw(V).values(),default=0)>=0:continue
                    for j in range(D+4,len(V),2):
                        assert all(V[k]>=V[k-j] for k in range(j,(len(V)+j)//2))
                        longer+=1
    print("small exterior products",basic,"additional strings",longer)

if __name__=="__main__":
    products()
    for nu in ((4,1),(4,3,1),(4,1,1),(4,2),(4,3),(4,3,3)):
        diff=add(direct(9,6,nu),direct(6,9,nu),-1)
        check(diff)
        print("ordinary at 6,9",nu,"gain",sum(diff))
