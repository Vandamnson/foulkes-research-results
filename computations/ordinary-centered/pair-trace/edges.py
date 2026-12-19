"""Check both kinds of transfer, the invariant on supports and the inverses."""
from collections import Counter
from itertools import combinations_with_replacement, permutations
from traces import theta
from criterion import family


def valid(h,a,i,q,alpha):
    j=q+len(alpha)+1
    z=max(alpha,default=0)
    return (2<=q<a and j>=h and z<=i and j+max(z,a+1)<=i+a
            and all(x>h//4 for x in alpha) and 6*(1+len(alpha))<=h)


def forward(h,a,i,q,alpha):
    assert valid(h,a,i,q,alpha)
    H,c=(h+6)//7,h//4
    j=q+len(alpha)+1
    internal=bool(alpha and alpha[-1]>a+1)
    if internal:
        R=alpha[-1]
        rest=alpha[:-1]
        T=R-H
    else:
        R=j+1
        rest=alpha
        T=a-H+1
    assert 48*sum(k>T for k in rest)<h
    for t in range(T,T+H):
        if t+1 in rest:
            continue
        shifted=tuple(k-(k>t) for k in rest)
        L=sum(k>t for k in rest)
        assert L==sum(k>t for k in shifted) and len(set(rest))==len(set(shifted))
        for x in range(c+1,T+1):
            y=R+L-x
            if not c<y<=T or x==y or x in shifted or y in shifted:
                continue
            yield internal,t,x,y,tuple(sorted(shifted+(x,y)))


def inverse(i,internal,q_out,beta,t,x,y):
    assert beta.count(x)==beta.count(y)==1 and max(x,y)<=t
    L=sum(k>t for k in beta)
    original=tuple(k+(k>t) for k in beta if k not in (x,y))
    R=x+y-L
    if internal:
        return q_out,original+(R,)
    j=R-1
    return j-1-len(original),original


def grid(h,a,i,values,max_length):
    H=(h+6)//7
    stats=Counter()
    for l in range(max_length+1):
        for alpha in combinations_with_replacement(values,l):
            if 48*sum(k>a-H+1 for k in alpha)>=h:
                continue
            for j in sorted({h,(h+a)//2,a,a+l}):
                q=j-1-l
                if not valid(h,a,i,q,alpha):
                    continue
                total=0
                for inside,t,x,y,beta in forward(h,a,i,q,alpha):
                    u=sum(v>t for v in beta)
                    assert 6*theta(x,y,u)>h*h
                    total+=1
                    if inside:
                        assert len(beta)==l+1 and max(beta)<max(alpha)
                        # The support/maximum rule is preserved. The length
                        # bound is retested by Pieri on positive outputs.
                        assert 1+q+len(beta)+max(a+1,max(beta))<=i+a
                        assert sum(beta)==sum(alpha)
                        out=q
                    else:
                        out=i-len(beta)
                        assert max(beta)<=a and out>=q and sum(beta)+out-q==i+sum(alpha)
                    assert (q,alpha)==inverse(i,inside,out,beta,t,x,y)
                    stats["internal" if inside else "final"]+=1
                    stats["several shifted"]+=u>1
                assert 6*48*total>=41*H*h
                stats["inputs"]+=1
    print((h,a,i),dict(sorted(stats.items())),flush=True)


def backwards(h,a,i,beta,q_out,internal):
    H=(h+6)//7
    assert internal or q_out==i-len(beta)
    stats=Counter()
    supports=set()
    for x,y in permutations(set(beta),2):
        if beta.count(x)!=1 or beta.count(y)!=1:
            continue
        count=0
        for t in range(max(x,y),i):
            q,alpha=inverse(i,internal,q_out,beta,t,x,y)
            if not valid(h,a,i,q,alpha):
                continue
            j=q+1+len(alpha)
            if internal:
                z=alpha[-1]
                if not (z>a+1 and z==max(alpha) and z-H<=t<z):
                    continue
                T=z-H
                old=alpha[:-1]
            else:
                if max(alpha,default=0)>a+1 or not a-H<t<=a:
                    continue
                T=a-H+1
                old=alpha
            if max(x,y)>T or 48*sum(k>T for k in old)>=h:
                continue
            assert (internal,t,x,y,beta) in forward(h,a,i,q,alpha)
            supports.add(j)
            count+=1
        assert count<=H+(h//48 if internal else 0)
        stats["edges"]+=count
        stats["max per pair"]=max(stats["max per pair"],count)
        stats["ordered pairs"]+=bool(count)
    print("reverse",("internal" if internal else "final"),"distinct j",len(supports),
          dict(sorted(stats.items())))
    assert stats["edges"] and (internal or len(supports)>1)


if __name__=="__main__":
    grid(78,100,136,(20,42,50,78,97,101,108,136),2)
    grid(104,115,144,(27,52,60,99,116,118,142,144),3)
    backwards(104,128,149,(31,41,50,54,59,70,77,87,103),140,False)
    backwards(104,128,170,(32,42,54,68,73,75,81,96,126),112,True)
    k=family(1)
    out=next(forward(k.h,640,768,510,(768,)))
    assert out[0] and out[-1][-1]<=641
    end=next(forward(k.h,640,768,510,out[-1]))
    assert not end[0]
    print("sample path","q=510",(768,),out,end)
