"""Exact delay certificate for increments. Validate the short rational calculation as well."""
from itertools import accumulate
from math import comb, log, sqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / "linear-area"))
from finite import no_ones, inverse

assert __debug__

def bound(A,Q):
    step = A+1
    v=Q[:]
    for _ in range(4):
        v=list(accumulate(v))
    v=inverse(inverse(v,step),step)
    cost = [0]*len(Q)
    for j in range(len(Q)-A):
        cost[A+j] = 8*(3*(v[j]-(v[j-1] if j else 0)) - (2*v[j-step] if j>=step else 0))
    return cost

def long_form(A,Q):
    v=[0]*len(Q)
    r = 2
    while (start := (r-1)*(A+1)-1)<len(Q):
        for n in range(start,len(Q)):
            v[n]+=8*(r+1)*sum(Q[k]*comb(n-start-k+r+2,r+2) for k in range(n-start+1))
        r+=1
    return v

def run():
    assert all(2*(r-1)>=r+1 for r in range(3,300))
    count=0
    for i in range(1,64):
        for h in range(64):
            for k in range(h+1):
                alpha=i*(i+1)//2-i*h+h+(h-k)*(h-k-1)//2
                assert alpha==i+(h-k-i+1)*(h-k-i)//2-(i-1)*k
                assert alpha+i*k>=i+k
                count+=1
    print("exponent identities",count)
    Q=no_ones(80000)
    for A in [3,4,7,12,17,19,26,31,40,83,120]:
        assert bound(A,Q[:181])==long_form(A,Q[:181])
    print("direct and rational costs agree for 11 delays and indices 0 through 180")
    for a,p in [(512,64),(1024,128),(2048,256),(4096,512),(4096,1024),(4096,64)]:
        A=a-2*p-1
        v=bound(A,Q)
        n=next(j for j in range(2,len(Q)) if v[j]>=Q[j])
        N=int(A*A/(25*log(A)**2))
        assert N<n and sqrt(N)*(5*log(sqrt(N))+log(288))<1.2*A
        print("a",a,"p",p,"A",A,"certificate through",n-1,
              "common B-b through",n-1-p//2,"simple bound",N)
if __name__=="__main__":
    run()
