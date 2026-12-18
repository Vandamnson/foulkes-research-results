"""Exact uncentered hook polynomials, with no asymptotic approximations."""
from functools import cache
import operators
from full import ordinary

# A Gaussian g(i,j) has coefficient sum <=2^(i+j).
# In (2) the four relevant parameter sums taken in pairs are
# k+x+a+y-1 and k+y+b+x-1, each <=2(a+b).
# Width 22 bytes handles the finite grid below, including subtraction.
width=22
bits=8*width
unit=1<<bits


@cache
def string(n):
    return ((1<<(n*bits))-1)//(unit-1)


@cache
def gauss(i,j):
    if i>j:return gauss(j,i)
    if i==0:return 1
    return gauss(i,j-1)+(gauss(i-1,j)<<(bits*j))


def raw(a,b,k):
    d=b-a
    x=a-k-1
    y=x+d
    D=a*b-2*a-k*k-1
    assert 2*(a+b)+k.bit_length()+6<bits
    v=gauss(b,x)*gauss(k-1,y)
    f=gauss(k,x)*gauss(a,y-1)
    g=gauss(k,y)*gauss(b,x-1)
    u=f-(g<<(bits*d))
    p,rem=divmod((u<<(bits*k))-u,unit-1)
    assert not rem
    assert ((p<<(bits*a))-p)*(unit-1)==(v<<(bits*(b-1+d)))-(v<<(bits*(b-1)))-(v<<(bits*d))+v
    if d==1:assert p==gauss(a+1,x)*gauss(a-k,k-1)
    mid=unit//2
    data=(p+(string(D+1)<<(bits-1))).to_bytes(width*(D+1),'little')
    co=[int.from_bytes(data[j:j+width],'little')-mid for j in range(0,len(data),width)]
    assert co==co[::-1] and co[0]==1 and min(co)>=0
    return [u-(co[i-1] if i else 0) for i,u in enumerate(co[:D//2+1])]


def missing(a,x,d):
    # Direct small-denominator formula of Section 3 including the center.
    y=x+d
    k=a-x-1
    b=a+d
    hi=(a*b-2*a-k*k-1)//2
    vals=[1]+[0]*hi
    parts=list(range(1,x+1))+list(range(1,y+1))
    parts.remove(d)
    for j in parts:
        for n in range(j,hi+1):vals[n]+=vals[n-j]
    for j in range(k,b+x+1):
        if j in (a,b):continue
        for n in range(hi,j-1,-1):vals[n]-=vals[n-j]
    return vals


def run():
    triples=entries=oracle=checked=0
    zero=[]
    gap_one_zero=0
    for a in range(3,31):
        for d in range(1,18):
            for k in range(1,a-1):
                b=a+d
                x=a-k-1
                vals=raw(a,b,k)
                triples+=1
                entries+=len(vals)
                assert min(vals)>=0
                if d>=2:
                    zero.extend((a,b,k,j) for j,v in enumerate(vals) if not v)
                    if x<=3 and d<=5:
                        assert vals==missing(a,x,d)
                        checked+=1
                else:
                    gap_one_zero+=vals.count(0)
                if a<=10 and d<=4:
                    nu=(2,)+(1,)*(k-1)
                    top=ordinary(b,a,nu)
                    bot=ordinary(a,b,nu)
                    shift=a+k*(k-1)//2
                    for B in range(2,(a*b-k-1)//2+1):
                        actual=top[B]-top[B-1]-bot[B]+bot[B-1]
                        assert actual==(vals[B-shift] if B>=shift else 0)
                        oracle+=1
    print('triples',triples,'coefficients at K>=0',entries)
    print('cycle comparisons including K<0',oracle,'small-denominator identities',checked)
    print('zeros at d=1, K>=0',gap_one_zero)
    print('all zeros (a,b,k,K) at d>=2, K>=0',zero)
    print('fixed x,d and large a: a x d central first difference')
    for a in (100,1001,10000):
        for x,d in [(1,2),(1,3),(2,2),(3,5)]:
            vals=missing(a,x,d)
            assert min(vals)>0
            print(a,x,d,vals[-1])


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    run()

