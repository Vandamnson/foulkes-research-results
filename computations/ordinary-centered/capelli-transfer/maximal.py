"""Support bounds and all maximizing graphs at the minimum width."""
from marks import product, bracket, patterns
from functools import cache


@cache
def graph(q,S,spare):
    p=[bracket('C','u')]*3+[bracket('D',str(i)) for i in range(3)]
    goal={'C':4,'D':3}
    need={'C','D'}
    if q==3:
        p+=[bracket('H','p')]*2+[bracket('H','w')]
        goal.update(H=2,p=1)
    r=S-len(goal)
    J=r%2 and spare
    if J:
        p+=[bracket('J','w1'),bracket('J','w2')]
        goal['J']=2
        need.add('J')
        r-=1
    if r%2:
        p+=[bracket('C','s'),bracket('s','v')]
        goal['s']=1
        r-=1
    else:
        p.append(bracket('C','v'))
    for j in range(r//2):
        a,b='A'+str(j),'B'+str(j)
        p+=[bracket(a,b)]*2
        goal.update({a:1,b:1})
    test=product(*p)
    k=len(p)
    used=len(test[0])
    assert len(goal)==S and used<=23 and k<=23
    assert k==S+q+3+int(J) and used==k+int(J)
    D=24-k
    assert k<=22
    deg=24-used
    assert deg<=D
    for i in sorted(need,key=goal.get):
        assert D+goal[i]>deg
        deg+=1
    assert deg==D+2
    bad=ok=0
    for u,d,donors,c in patterns(test):
        assert u in {'u','C'}
        h=sum(x>=2 for x in d.values())
        assert h>=q
        if len(d)>S or (len(d)==S and not spare and h>q):
            bad+=1
            continue
        assert u=='u' and d==goal and need==donors
        ok+=1
    assert ok==1
    print('q',q,'support',S,'more than q',spare,'order',k,'occupied',used,'discarded',bad)
    return bad+ok


if __name__=='__main__':
    count=0
    for q in (3,2,1):
        for S in range(1,17):
            for h in range(q,S+1):
                if q==3:
                    if S<5 or S+h>19 or (S+h>=16 and h>4):
                        continue
                if q<=2 and S>12:
                    continue
                if q==2 and S>=5 and h>2:
                    continue
                if q==1 and h!=1:
                    continue
                assert S+2*h<=23 and 22-S-h+2>=5
                for ell in range(22, S+2*h+1):
                    assert h>=3 and q==3
                    doubles=S+2*h-ell
                    assert doubles==0 or (doubles==1 and (ell,S,h)==(22,15,4))
                if q>1:
                    graph(q,S,h>q)
                count+=1
    print('permitted maximizing triples',count,'parameter choices for the graphs',graph.cache_info().currsize)
