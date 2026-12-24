"""Price certificate for the fully occupied growing-dimensional example."""
from fractions import Fraction as Q
from math import comb
assert __debug__


def brute(t,L):
    if not t:
        yield ()
    else:
        for i in range(L+1):
            for u in brute(t-1,L-i):
                yield (i,)+u


def check(t,ratio,direct):
    l=t+3
    Y=ratio*l
    H=B=qsum=slack=0
    for s in range(l):
        count=comb(s+t-1,t-1)
        length=Y-s*ratio
        H+=count*length
        B+=count*comb(length,2)
        qsum+=count*length*s
        slack+=count*comb(length+1,2)
    q,rem=divmod(qsum,t)
    assert not rem and B>=q>=1
    assert B+ratio*t*q+slack==Y*H
    if direct:
        vectors=[(i,)+u for u in brute(t,l-1)
                 for i in range(Y-sum(u)*ratio)]
        assert H==len(vectors)
        assert (B,)+(q,)*t==tuple(map(sum,zip(*vectors)))
        assert slack==sum(Y-v[0]-ratio*sum(v[1:]) for v in vectors)
        assert max(v[0]+ratio*sum(v[1:]) for v in vectors)==Y-1
    a=2*H
    k=t+2
    first=a*(a+1)-(B+1)-t*(q+1)-(H-k)
    assert first>=B+1 and H>=k
    assert a-(a-H)==H and a-2*(H-k)-3*(a-H)<0
    excess=Q(B+1+ratio*t*(q+1)+slack,Y)-H
    assert excess==Q(1,Y)+Q(t,l)<1
    if not direct:
        print("k",k,"bits of H",H.bit_length(),"relative excess <",f"2^-{H.bit_length()-1}")


if __name__=="__main__":
    for t in range(2,7):
        for ratio in (1,2,5):
            check(t,ratio,True)
    print("15 enumerated examples agree with the sums")
    for t in range(2,13):
        check(t,2**(2**t),False)
