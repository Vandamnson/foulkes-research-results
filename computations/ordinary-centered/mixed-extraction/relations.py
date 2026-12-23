"""Test the necessary mixed relations. Use ranks modulo p only as lower bounds."""
from ranks import *
from operators import mark, sub

def residual(U):
    v=Counter()
    for (u,M),c in U.items():
        for (w,N),b in extract(M).items():
            v[u,w,N]+=b*c
    v=clean(v)
    y=Counter()
    for (u,w,N),c in v.items():
        if u<w:y[0,u,w,N]+=c
        if u>w:y[0,w,u,N]-=c
        y[1,add(u,w),(),N]+=c
    return v,clean(y)

def rank_bound(col):
    # A row touching few columns makes a useful pivot in the sparse test.
    count=Counter()
    for v in col:
        count.update(v.keys())
    order={x:i for i,x in enumerate(sorted(count,key=count.get))}
    return rank([{order[t]:v for t,v in g.items()} for g in col],10009)

def test_rel(a,wt):
    h=len(wt)
    J=[]
    for T in combinations(powers(h,a-1),a+1):
        m=sub(wt,weight(T))
        if min(m)>=0:
            J.append(mark(m,T))
    K,Z=zip(*(residual(G) for G in J))
    rk=rank_bound(K)
    rz=rank_bound(Z)
    assert rk==len(J)
    assert rz<=rk
    if len(J)<=80:
        assert rank(K)==rk and rank(Z)==rz
    print('a',a,'weight',wt,'J',len(J),'mixed',rk,'test',rz,
          'loss at most',len(J)-rz,'rational' if len(J)<=80 else 'modulo 10009',flush=True)

if __name__=='__main__':
    for a,wt in [(4,(6,5,5)),(5,(14,10,1)),(5,(15,6,4)),(5,(12,9,4)),(5,(9,8,8))]:
        test_rel(a,wt)
