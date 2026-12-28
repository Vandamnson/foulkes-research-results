"""The remaining finite checks for the first exterior difference."""
from math import comb
import sys
sys.path.insert(0,'../last-layer')
from early import negative,diff,hw,certificate,direct
from small import gaussian,brackets,update
assert __debug__

def widths(X):
    return sorted({t for e in negative(X,X+1,1)
                     for t in range(max(X,5,e-1),e+2)})

def limit(X,t):
    return max(6*(t+2),112-(2*X+1),3*X*(X+1))

def short():
    for X in (2,3,4):
        D=2*X+1
        H=X*(X+1)
        count=0
        for t in widths(X):
            assert certificate(D,t,1,H) is True
            for n in range(t+5,160,2):
                assert direct(D,t,1,n,H,[X])==0
                count+=1
        print("X",X,"width parameters",widths(X),"partial fractions from 160, finite points",count)

def finite(X):
    D=2*X+1
    H=X*(X+1)
    assert max(negative(X,X+1,1))==H-2
    count=tests=0
    for n in range(min(widths(X))+5,max(limit(X,t) for t in widths(X))):
        ts=[t for t in widths(X) if t+5<=n<limit(X,t) and (n-t)%2==1]
        if not ts:continue
        out={t:[0]*(H//2) for t in ts}
        f=gaussian(n,D-2)
        for j in range(max(ts)+3):
            if j:
                f=update(f,n+2-j,j)
                f=update(f,n+D+j-2,D+j-2)
            assert len(f)-1==j*(n+1-j)+n*(D+j-2)
            assert sum(f)==comb(n+1,j)*comb(n+D+j-2,n)
            if j==2:continue
            for t in ts:
                if j>t+2:continue
                sign=(-1)**(t+2-j)*(1 if j>2 else -1)
                a=t+3-j
                b=abs(j-2)
                assert (len(f)+a+b)%2==1
                for l in range(H//2):
                    out[t][l]+=sign*brackets(f,2*l+2,a,b)
        for t,row in out.items():
            assert min(row)>=0,(X,t,n,row.index(min(row)))
            tests+=len(row)
            count+=1
    print("X",X,"width parameters",widths(X),"finite points",count,"central differences",tests)

def exterior():
    for X in range(10,22):
        R=X*(X+1)-2
        assert {e:v for e,v in negative(X,X+1,1).items() if e>=4}=={R:{0:1}}
        mu=hw(diff(X,X+1,1))
        for e in range(R-2,R+3):
            for w in range(12,2*R-11):
                if (e-w)%2:continue
                assert sum(mu.get(j,0) for j in range(abs(e-w),e+w+1,2))>=3
        assert [mu.get(R+2-2*j,0) for j in range(7)]==[1,-1,1,0,1,0,2]
    print("X 10 through 21 verified exterior tests for e >= 4, coverage intervals and top seven multiplicities")

if __name__=='__main__':
    exterior()
    short()
    for X in range(5,10):finite(X)
