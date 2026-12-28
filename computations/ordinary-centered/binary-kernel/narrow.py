"""A central constituent pays for the smaller exterior power."""
from itertools import combinations
from functools import cache
from math import lcm


def test():
    end=130+9*840
    p=[[1]+[0]*(8*end)]
    terms={}
    for j in range(1,9):
        a=p[-1].copy()
        for k in range(j,len(a)):
            a[k]+=a[k-j]
        p.append(a)
        terms[j]=[(r,sum(S)) for r in range(j+1)
                  for S in combinations(range(1,j+1),r)]

    def weight(j,h,e):
        q=2*h-1-j
        return sum((-1)**r*p[j][i] for r,b in terms[j]
                   if (i:=j*q//2-e-r*q-b)>=0)

    def surplus(j,h):
        def c(r):
            return weight(r,h,h-1)-weight(r,h,h)
        return c(j)-c(j-1)-weight(j-2,h,0)

    for j in range(3,9):
        step=lcm(*range(1,j+1))
        low=[]
        for h in range(130,130+step):
            v=[surplus(j,h+i*step) for i in range(j+1)]
            low.append(v[0])
            while len(v)>1:
                assert v[0]>=0,(j,h,v)
                v=[b-a for a,b in zip(v,v[1:])]
            assert v==[0]
        print("index",j,"progressions",step,"least initial surplus",min(low))


if __name__=="__main__":
    test()
