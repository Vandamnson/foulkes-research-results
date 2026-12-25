"""Check the numerical implications and the replacement cases for unordered sizes."""
from collections import Counter

assert __debug__


def lists(a, room, last, lim):
    yield ()
    if lim:
        for i in range(1,min(last,room,a)+1):
            for v in lists(a,room-i,i,lim-1):
                yield (i,)+v


def inspect(a):
    states = Counter()
    cap = 3*a//2-5
    for b in lists(a,cap,a,a):
        m = len(b)
        p = sum(b)
        r = a-m
        k = b.count(1)
        d = [a-i for i in b]
        big = b and b[0]>=a-2
        if big:
            assert m+1<a//2 and p-b[0]+1<b[0]
            states['large']+=1
            continue
        if r>=3:
            assert all(e>=i+2 for i,e in enumerate(d,1))
            if m<r:
                states['exterior']+=1
                continue
            assert a+m-2<2*(a-1)
            for size in (1,2):
                if size not in b or r<size+2:
                    continue
                assert m+size-1<a+1-(r-1)
                assert a+m-2<2*(a-size)
                # Each replacement distributes the labels into blocks
                # disappearing and additions to surviving blocks.
                for gone, attached in ([((),1),((1,),0)] if size==1 else
                                       [((),2),((1,),1),((1,1),0),((2,),0)]):
                    assert sum(gone)+attached==size
                    n=m-1+len(gone)
                    assert n<=a-3
                    if gone and gone!=(size,):
                        assert size==2 and max(gone)==1
            n = m-k
            t = sum(c>=3 for c in b)
            if r+k>n:
                states['single']+=1
                continue
            assert m<=a-5 and r+k>t and p>=2*n+t
            states['double']+=1
        elif r==2:
            h=(k+1)//2
            assert k>=a//2+1 and h>=2
            assert m-h+1<=m-1
            assert min(d)-2>=m-h
            assert all(e>=i+1 for i,e in enumerate(d,1))
            assert a+m-2<2*(a-1)
            assert r+k>m-k
            states['pair']+=1
        else:
            assert k>0
            states['short']+=1
    return states


if __name__=='__main__':
    total=Counter()
    for a in range(6,31,2):
        S=inspect(a)
        print(a,sum(S.values()),sorted(S.items()))
        total.update(S)
    print('profiles',sum(total.values()),sorted(total.items()))
    assert min(total.values())>0 and len(total)==6
    for n in (3,4,5,10,20):
        t=9*n+1
        y=sum(i for j in range(1,t+1) for i in range(t-j+1))
        p=sum(j for j in range(1,t+1) for i in range(t-j+1))
        a=2*(p+5)//3
        M=t*(t+1)//2
        N=a-M
        assert p==3*a//2-5 and a%2==0 and 4*M<a and N>t
        assert y==(t+1)*t*(t-1)//6
        print('endpoint',a,'outside',p,'second',1+y+N*(N-1)//2)
