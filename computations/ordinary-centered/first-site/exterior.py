"""Short exterior differences for the first-site consequences."""
import sys
sys.path.insert(0,"../common-roots")
from odd import diff,hw,G

def negative(f,e):
    d=len(f)-1
    for j in range(e+1,(d+e)//2+1):
        if f[j]<f[j-e-1]:return True
    return False

if __name__=="__main__":
    total=0
    odd=0
    first=0
    lengths=0
    for D in range(5,44,2):
        for X in range(2,D//2+1):
            for i in range(1,X):
                v=diff(X,D-X,i)
                total+=1
                assert min(v)>=0
                top=len(v)-1
                for e in range(1,top,2):
                    assert not negative(v,e),(D,X,i,e)
                    odd+=1
                if i>=2:
                    if X>=i+10 or i%2==0 or (D>=2*X+3 and i>=6):
                        assert min(hw(v).values(),default=0)>=0
                    if D>=2*X+5:assert min(hw(v).values(),default=0)>=0
                    continue
                for e in range(1,top):
                    first+=1
                    if not negative(v,e):continue
                    lengths+=1
                    assert X-max(2,e-1)<=9
                    if D>=2*X+3:assert e<=4
    print("exterior triples",total,"odd multipliers",odd)
    print("first index tests",first,"lengths with a loss",lengths)
    for n,p in ((5,18),(5,4),(6,15),(10,9),(14,7)):
        mult=hw(G(n,p)).get(0,0)
        assert mult>0
        print("invariant",n,p,mult)
