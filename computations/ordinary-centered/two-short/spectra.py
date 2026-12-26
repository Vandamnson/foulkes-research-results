"""Direct eigenspace losses on the upper endpoint at small finite orders."""
from collections import Counter
from itertools import combinations,combinations_with_replacement as words


def loss(a,b,m):
    sums=Counter()
    for i,s in a.items():
        for j,t in b.items():
            sums[(i+j)%m]+=s*t
    return sum(sums.values())-max(sums.values())


def classdim(a):
    return len(a)**2-sum(n*n for n in Counter(a).values())


def count(f,k):
    n=0
    margin=1000
    for m in range(2,6):
        cores=[]
        for a in words(range(m),f):
            cube=Counter(sum(s)%m for s in words(a,3))
            cores.append((classdim(a),Counter(a),cube))
        for b in words(range(m),k):
            low=Counter(sum(s)%m for s in combinations(b,k-3))
            high=Counter((sum(b)-x)%m for x in b)
            row=classdim(b)
            for u,lin,cub in cores:
                if u+row==0:
                    continue
                diff=loss(low,lin,m)+loss(high,cub,m)-u-row
                assert diff>0,(f,k,b,lin,m)
                margin=min(margin,diff)
                n+=1
    return n,margin


if __name__=="__main__":
    for f in (3,4):
        for k in range(4,8):
            print("f k",f,k,"finite pairs and minimum margins",*count(f,k))
