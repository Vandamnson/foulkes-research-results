"""Seven occupied sites, with both of the marked tails of length one."""
import sys
sys.path.insert(0,"../four-twos")
from binary import *

def charge(x,y):
    return combine((mul(B((7+x)*(7+y)+beta+1-g*k),G(g-2,k)),1)
                    for g,beta in ((3,-13),(4,-17)) for k in range(x+1,y+1))

p=[1]+[0]*3200
for k in range(1,7):
    for i in range(k,len(p)):p[i]+=p[i-k]

def den(j):return p[j] if j>=0 else 0

def coeff(P,k):
    return den(k)-sum(den(k-P-i) for i in range(1,7))+sum(
        den(k-2*P-i-j) for i,j in combinations(range(1,7),2))

def bound(P,i):
    return coeff(P,i*P//2)-coeff(P,(i-1)*P//2)-P*(P//2+2)

def verify(f,x,step):
    d=differences({(j,):f(x+step*j) for j in range(7)})
    assert min(d.values())>=0 and d[6,]==0,(x,d)

if __name__=="__main__":
    for j in range(11):
        assert p[j]>=1+j//2
        assert p[j]+den(j-1)+den(j-2)>=j+1+j*j//4
    for j in range(11,71):
        verify(lambda t:p[t]-t-1-t*t//4,j,60)
    for i in range(2,6):
        for P in range(50,170):
            verify(lambda t:bound(t,i),P,120)
    print("partition bounds on 60 progressions and four sets of 120 progressions")
    count=0
    for m in range(1,45):
        for x in range((m+1)//2):
            y=m-x
            check(add(mul(B(2),D(7,x,y,5)),charge(x,y),-1))
            count+=1
    print("finite cost comparisons",count)
