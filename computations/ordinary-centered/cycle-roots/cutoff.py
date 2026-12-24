"""One cutoff for retained rows and for both column counts, with a shifted rank."""
from collections import Counter
from random import Random
assert __debug__


def check():
    counts=Counter()
    r=Random(27142)
    for a in (450,650,900):
        for gap in (1,40,90,150,220):
            n=a+gap
            for _ in range(130):
                base=r.randrange(1,12)
                initial=[a-r.randrange(16) for j in range(base)]
                tall=[r.randrange(5,a-16) for j in range(r.randrange(2,9))]
                square=r.randrange(16,44)
                cols=sorted(initial+tall,reverse=True)
                leading=[a*a,3*a,a]+[r.randrange(64,300) for j in range(r.randrange(2,8))]
                leading.sort(reverse=True)
                L=len(leading)
                heights=[max(L,h) for h in cols]
                rows=leading+[sum(h>=i for h in heights)+square*(i<=square+L)
                              for i in range(L+1,a+1)]
                assert sorted(rows,reverse=True)==rows
                # Only columns with index <= a can have height at least three.
                diff=Counter(rows)
                v=a
                ht=[]
                for j in range(1,a+1):
                    v-=diff[j-1]
                    ht.append(v)
                sizes=set(rows[2:])|{min(u,n-u) for u in ht}
                gap0,H=max((min(abs(h-s) for s in sizes),h) for h in range(75,151))
                t=sum(x>H for x in rows)
                c=sum(n-x<H for x in ht)
                last=sum(x>H for x in ht)
                if gap0<=t:
                    counts["gap insufficient before subtracting t"]+=1
                    continue
                m=last-c
                assert 3<=t<=L and 0<=c<=last<=len(cols)
                assert rows[t-1]>=H+gap0
                h=[x-t for x in ht[c:last]]
                assert all(min(x,n-x)>=H+gap0-t for x in h)
                assert rows[t-1]>=last
                pad=rows+[0]*gap
                G=[x-last for x in pad[t:] if x>last]
                V=[c-x for x in reversed(pad[t:]) if x<c]
                old=[c-x for x in reversed(pad[t:-1]) if x<c]
                assert V[int(bool(c)):]==old
                assert max(len(G),len(V),max(G,default=0),max(V,default=0))<=H-gap0
                assert sum(pad[t:])==c*(n-t)+sum(h)+sum(G)-sum(V)
                counts["separated cuts"]+=1
                counts["retained formerly near-full column"]+=c<base
                counts["both residual diagrams"]+=bool(G and V)
                counts["tall and long at the same cut"]+=bool(t>3 and m)
                for l in range(m+1):
                    price=sum(n-x for x in h[:l])+sum(h[l:])
                    width=c+l
                    assert sum(abs(x-width) for x in pad[t:])==sum(G)+sum(V)+price-t*l
                    counts["distance identities"]+=1
    for k,v in counts.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    check()
