"""Verify transfer bounds and the ordered tests, including the single triple."""
from collections import Counter
from comparison import parts


def padded(s,m):
    for x in parts(s,m,s):
        yield x+(0,)*(m-len(x))


def finish(R,slots):
    for h,d in sorted(slots):
        assert R>=h,(R,slots)
        R+=d-h
    return R


def ordinary(b):
    n=b-1
    count=Counter()
    for m in range(b//2,n+1):
        doubles=n-m
        singles=m-doubles
        for size in range(n-1):
            for s in range(size+1):
                for x in padded(s,doubles):
                    for y in padded(size-s,singles):
                        slots=[(h,2) for h in x]+[(h,1) for h in y]
                        if min(x+y)==0:
                            assert finish(0,slots)==n-size
                            count['start at zero']+=1
                        else:
                            assert (x+y).count(1)>n-size and 1 in x
                            slots.remove((1,2))
                            for d in (1,2):
                                if (1,d) in slots:
                                    rest=slots.copy()
                                    rest.remove((1,d))
                                    assert finish(d,rest)==n-size
                            count['alternating']+=1
    return count


def triple_end(j,x,R,stats):
    # Start with R>=2 or with a zero among the doubles or at j.
    if j<=2:
        assert finish(R,[(j,3)]+[(h,2) for h in x])==2
        stats['small triple']+=1
    elif max(x)>=3:
        R=finish(R,[(h,2) for h in x if h<=2])
        assert R>=j and finish(R-j+3,[(h,2) for h in x if h>2])==2
        stats['two large']+=1
    elif max(x)>0:
        c=x[0]
        R=finish(R,[(h,2) for h in x[1:]])
        assert R==c+j-3 and R>=j-2
        for t in range(1,c+1):
            assert R>=t and R-t>=c-t and R-c+2>=j-t
        stats['last pair']+=1
    else:
        assert R==0 and j==2*len(x)+1
        stats['pure']+=1


def narrow(b):
    n=b-1
    M=b//2-1
    stats=Counter()
    for size in range(n-1):
        for j in range(size+1):
            for x in padded(size-j,M-1):
                if min((j,)+x)==0:
                    if size==n-2:triple_end(j,x,0,stats)
                    else:
                        assert finish(0,[(j,3)]+[(h,2) for h in x])==n-size
                        stats['zero and q>=3']+=1
                elif size==n-2:
                    # All binary weights of the exceptional derivative.
                    if j>=3:
                        assert x[-2:]==(1,1)
                        triple_end(j,x[:-2],2,stats)
                    else:
                        h=x[-1]
                        assert min(h,j)==1 and max(h,j)<=2
                        assert finish(5-j-h,[(k,2) for k in x[:-1]])==2
                    stats['positive binary']+=1
    for p in range(2,M):
        for ones in (p,p-1):
            v=[1]*ones+[2]*(M-ones)
            for j in range(M):
                i=0
                for l in range(1,M):
                    R=4+int(j in (i,l))-1-v[l]
                    rest=[(h,2+int(k==j)) for k,h in enumerate(v) if k not in (i,l)]
                    if ones==1 and R==1:
                        assert p==2 and len(rest)>p and (2,3) in rest
                        rest.remove((2,3))
                        rest.remove((2,2))
                        R=2
                        stats['test 3']+=1
                    finish(R,rest)
                    stats['diagonals']+=1
    assert stats['pure']==1
    return stats


def transfers():
    total=0
    for b in range(12,1002,2):
        for k in range(1,b):
            cap=(b-1)//k
            donor=max(1,b-2*k)
            assert cap<=donor or (k==1 and cap==donor+1)
            total+=1
    print('transfer bounds through 1000',total)


if __name__=='__main__':
    transfers()
    for b in range(12,24,2):
        print('b',b,'ordinary',dict(sorted(ordinary(b).items())))
        print('b',b,'narrow',dict(sorted(narrow(b).items())))
