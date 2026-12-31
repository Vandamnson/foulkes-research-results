"""Compute both horizontal strips and compare with the maximum and formula."""
from math import isqrt
from branch import partitions, coefficient, pleth


def rule(theta):
    odd = [a for a in theta if a%2]
    if len(odd)==3:
        return int(len(set(odd))==3)
    if len(odd)!=1:
        return 0
    even = {a-a%2 for a in theta if a>=2}
    return len(even)-1-int(odd[0]+1 in even)


def ways(theta, size):
    # Horizontal removal to an even partition chooses the remaining
    # even size in each interval [next, current].
    ways = [1]+[0]*size
    for a,b in zip(theta,theta[1:]+(0,)):
        nxt = [0]*(size+1)
        for t in range(a%2,min(a-b,size)+1,2):
            for i in range(size-t+1):
                nxt[i+t] += ways[i]
        ways=nxt
    return ways[size]


def transpose_back(theta, n, q):
    assert len(theta)<=n-2 and max(theta)<=q
    return (q+1,)+(q,)*(n-1-len(theta))+tuple(q-y for y in reversed(theta))


def bound(n,c):
    return min((isqrt(8*n+1)-1)//2,c//2)-1


def main():
    count = direct = tests = 0
    for n in range(4,18):
        by = {}
        for th in partitions(2*n+1,n-2):
            theta = tuple(x for x in th if x)
            v = rule(theta)
            assert v == ways(theta,3)-ways(theta,1) and v>=0
            by[theta[0]] = max(v,by.get(theta[0],0))
            count += 1
            if n<=6:
                for c in range(2,7 if n<6 else 5,2):
                    if theta[0] <= c+2:
                        lam = transpose_back(theta,n,c+2)
                        assert sum(lam)==n*c
                        assert coefficient(pleth(n,c,n),lam)==v
                        direct+=1
        for c in range(2,2*n+2,2):
            m = max((v for w,v in by.items() if w<=c+2),default=0)
            assert m==bound(n,c),(n,c,m)
            tests+=1
        print("n",n,"maximum",max(by.values()))
        pleth.cache_clear()
    print("width tests, shapes, direct",tests,count,direct)
    checked = 0
    for n in range(4,1001):
        t = (isqrt(8*n+1)-1)//2
        for c in sorted({2,4,max(2,2*t-2),2*t,2*t+2,2*n}):
            h = bound(n,c)+1
            if h==1:
                continue
            if h==2:
                theta = (6,3) if n==4 else (5,4)+(2,)*(n-4)
            else:
                theta=(2*h+1,)+tuple(range(2*h-2,0,-2))+(2,)*(n-h*(h+1)//2)
            assert sum(transpose_back(theta,n,c+2))==n*c
            assert rule(theta)==h-1
            checked+=1
    print("witnesses through n=1000",checked)


if __name__ == "__main__":
    main()
