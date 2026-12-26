"""Source in the even family from the Weyl numerator and a final Pieri strip."""
from collections import Counter
from itertools import combinations


def count(v,unpruned=False):
    a=4*v-1
    gamma=(3*v-2,2*v,2*v,v)
    lam=(a+4,)*v+(a+3,)*v+(a+1,)*(v-2)+(a,)*v+(0,)
    assert len(lam)==a and sum(lam)==a*(a+1)
    assert gamma==tuple(sum(x>=a+i for x in lam) for i in range(1,5))
    table=Counter()
    for g in range(2):
        for e in range(7):
            graphs=[]
            for es in combinations(list(combinations(range(4),2)),e):
                graphs.append(tuple(sum(i in pair for pair in es) for i in range(4)))
            for r in range((a+1) if unpruned else max(0,2*min(e,3)-e-g)):
                if (a-e-3*g-r)%2:
                    continue
                M=(a-e-3*g-r)//2
                N=a-e-g-M
                for j in range(min(N,M)+1):
                    if not unpruned and not 1-e<=j-v<=-g:
                        continue
                    xi=(N+M-j+g,M+g,M+g,j+g)
                    for wt in graphs:
                        dot=[xi[i]+3-i+wt[i] for i in range(4)]
                        if v>=16 and not unpruned:
                            assert 3*v-3<=dot[0]<=3*v+5
                            assert all(2*v-5<=x<=2*v+5 for x in dot[1:3])
                            assert v-4<=dot[3]<=v+3
                        if len(set(dot))<4:
                            continue
                        sign=(-1)**sum(x<y for x,y in combinations(dot,2))
                        x=tuple(y-3+i for i,y in enumerate(sorted(dot,reverse=True)))
                        if all(gamma[i]>=x[i]>=(gamma+(0,))[i+1] for i in range(4)):
                            assert sum(gamma)-sum(x)==r
                            table[e,g,r,j-v]+=sign
    return {k:n for k,n in table.items() if n}


if __name__=="__main__":
    expected={(e,0,r,c):1 for e,r,J in [(1,0,[0]),(2,1,[-1,0]),(3,0,[-2,-1,0]),
                                          (3,2,[-1]),(4,1,[-2,-1]),(5,0,[-2])]
              for c in J}
    for v in list(range(2,17))+[20,30,50,100]:
        table=count(v)
        assert table==expected
        if v<=16:
            assert count(v,True)==table
        assert sum((-1)**k[2]*n for k,n in table.items())==2
    print("all counts before truncation checked for v=2..16")
    print("additional truncated checks at v=20 30 50 100")
    print("e g r j-v unsigned net")
    for key,n in sorted(expected.items()):
        print(*key,n)
    print("source 5-4+1 = 2")
