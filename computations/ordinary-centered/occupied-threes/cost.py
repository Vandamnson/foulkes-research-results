"""Two correction terms at r=3 meet the sixth occupied site."""
from special import *

def charge(a,c):
    result=()
    for h,beta in ((3,-12),(4,-16)):
        for k in range(a-5,c-5):
            m=a*c+beta+1-h*k
            assert m>0
            result=add(result,mul(b(m),G(h-2,k)))
    return result

def main():
    p=[1]+[0]*700
    for k in range(1,6):
        for i in range(k,len(p)):p[i]+=p[i-k]
    def f(j):return p[j] if j>=0 else 0
    for j in range(60):
        L=[j+60*h for h in range(5)]
        FD([p[i]-1-i//2 for i in L])
        FD([p[i]+f(i-1)+f(i-2)-i-1-i*i//4 for i in L])
    for j in range(23,83):
        L=[j+60*h for h in range(5)]
        FD([p[y+5]-y*(y//2+2) for y in L])
        FD([p[2*y]-sum(p[y-i] for i in range(6))-y*(y//2+2) for y in L])
    print('four degree-four tests, 60 residue classes each')
    count=0
    for w in range(3,44,2):
        for x in range(1,w//2+1):
            a,c=6+x,6+w-x
            check(add(D(6,4,a,c),charge(a,c),-1),a,c)
            count+=1
    print('finite cost comparisons',count)
if __name__=='__main__':main()
