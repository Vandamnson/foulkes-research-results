"""Exact tests in Odd.md using centered weight lists and interval differences."""
from cluster import G, mul, add, hw
from functools import cache


def diff(u,k,i):
    return add(G(u+i,k-i),G(u-i,k+i),-1)


def test_layer(u,k,i,r=4,slack=0):
    if (u-k)%2==0 or u==i: return True
    v=diff(u,k,i)
    if min(hw(v).values(),default=0)>=0:return True
    assert min(v)>=0
    top=len(v)-1
    # Product highest weights by first-differencing a convolution with ones.
    # At output weight top+t-2*j the multiplicity is v[j]-v[j-t-1].
    def value(t,w):
        j=(top+t-w)//2
        if j<0 or j>top:return 0
        return v[j]-(v[j-t-1] if j>=t+1 else 0)
    def negative(t):
        return {top+t-2*j:-m for j in range(t+1,min(top,(top+t)//2)+1)
                if (m:=v[j]-v[j-t-1])<0}
    start=(r-1)*u-1+slack if i==1 else i
    neg={t:negative(t) for t in range(0,top)}
    if any(neg[t] for t in range(start,top)):
        return False
    if i==1:return True
    for s in range(1,top+i+1):
        needed={}
        for j in range(1,min(i,s)+1):
            t=s+i-2*j
            for w,m in neg.get(t,{}).items():
                needed[w]=needed.get(w,0)+m
        if any(value(s+i,w)<m for w,m in needed.items()):return False
    return True


def run():
    count=0
    for u in range(1,8):
        for k in range(u+1,u+12,2):
            for i in range(1,u+1):
                v=diff(u,k,i)
                top=len(v)-1
                for t in {0,1,3,top//2,top-1,top+1}:
                    check={top+t-2*j:m for j in range(min(top,(top+t)//2)+1)
                           if (m:=v[j]-(v[j-t-1] if j>t else 0))}
                    assert check==hw(mul(v,G(t,1)))
                    count+=1
    print('highest multiplicity formula vs convolution',count)
    for h in [3,6,12,18,24,32]:
        fail=[]
        for d in range(1,34,2):
            bad=[(u,i) for u in range(1,h+1) for i in range(1,u+1)
                 if not test_layer(u,u+d,i)]
            if bad: fail.append((d,bad[:5]))
        assert all(d==1 for d,_ in fail)
        print('h <=',h,'gaps 1,3,...,33. Exceptions to the test',fail,flush=True)


if __name__=='__main__':
    test_layer=cache(test_layer)
    run()

