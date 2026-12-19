"""Binary tail example. Count the complete plethysm and the selected subspaces separately."""
from collections import Counter
from functools import cache


def full(a,i,first,second):
    # Add vectors one at a time in increasing total degree. Zero slots are
    # then supplied uniquely for every support up to the requested bound.
    limit = first+1
    dp = [[[0]*(second+1) for x in range(limit+1)] for q in range(i+1)]
    dp[0][0][0] = 1
    def mult(n):
        def value(x,y):
            return sum(dp[q][x][y] for q in range(n+1)) if min(x,y)>=0 else 0
        def alt(x,y):
            return value(x,y)-value(x-1,y)-value(x,y-1)+value(x-1,y-1)
        return alt(first,second)-alt(first+1,second-1)
    for t in range(1,i+1):
        for y in range(min(second,t)+1):
            x=t-y
            for q in range(1,i+1):
                for row in range(x,limit+1):
                    src=dp[q-1][row-x]
                    dst=dp[q][row]
                    for col in range(y,second+1):
                        dst[col] += src[col-y]
        if t == a:
            square=mult(a)
            gain=mult(i)-square
    return mult(a)-square, gain


@cache
def table(excess):
    # Nonlinear degree v consumes v-1 units of excess. State coordinates
    # are the count of such sites and the second letter degree.
    if excess<0:
        return Counter()
    rows=[Counter() for _ in range(excess+1)]
    rows[0][0,0]=1
    for v in range(2,6):
        for y in range(v+1):
            for e in range(v-1,excess+1):
                for (j,m),z in rows[e-v+1].items():
                    rows[e][j+1,m+y] += z
    return rows[-1]


def kernel_weight(q,x,y):
    def weight(u,v):
        E=u+v-q
        return sum(number for (j,b),number in table(E).items() if 0<=v-b<=q-j)
    assert x+y+max(x,y)<=(q-1)*5
    return weight(x,y)-weight(x-1,y)-weight(x,y-1)+weight(x-1,y-1)


def marked(p,q,first,second):
    # After multiplication by 1-Y/X, a degree-p donor leaves only two terms.
    assert first+second-p+first <= (q-1)*5
    return kernel_weight(q,first-p,second)-kernel_weight(q,first+1,second-p-1)


def scalar(e):
    return sum(2*x+3*y+4*z==e for x in range(e//2+1)
               for y in range(e//3+1) for z in range(e//4+1))


def example(n,shift):
    R=sum(range(6,6+4*n))
    i=R+6*n
    a=i-1
    m,w=i+shift,R+2
    assert m+w+m <= a*5
    assert m+w-i+m <= (R-n-1)*5
    assert 6+4*n-1<=a and i-4*n==R+2*n
    source=[marked(i,R-h,m,w) for h in range(n+1)]
    syzygies=[marked(i+6,R-h-3,m,w) for h in range(n)]
    assert all(x>0 for x in source)
    if shift==0:
        assert source==[scalar(h+2) for h in range(n+1)]
        assert not any(syzygies)
    if shift==6:
        assert syzygies==[scalar(h+5) for h in range(n)]
    target=marked(R,i-4*n,m,w)
    image=sum(source)-sum(syzygies)
    assert 0<image<=target
    if n==1:
        cap,sites=full(a,i,m,w)
        assert sum(source)<=cap and target<=sites
        print("full",a,i,(m,w),"cap",cap,"sites",sites,"difference",sites-cap)
    print("n",n,"shift",shift,"source",sum(source),"overlap",sum(syzygies),
          "image",image,"polarized from",target)


def quadratic():
    count=0
    for n in [*range(2,1002),10**6,10**10,10**70]:
        for shift in (0,6):
            a,i,c=32*n-1,32*n,4*n+1
            l,area=4*n,2*n*(12*n+3)
            R,m=26*n,i+shift
            q0=i-l-1-2*n
            d=m+R+1+area
            assert d==24*n*n+64*n+1+shift
            assert R==q0+1 and c<8*n+1<R<=a and R+6*n==i
            assert d+m<=a*c and d-i-area+m<=(q0-n-1)*c
            assert 1<=q0-n<=q0<=a-l-1 and R+1<=min(i,R+1+shift)
            assert n+2+shift<=q0-n and n+4<=q0-(n-1)-3
            assert 2*n>=3 and 6<3*n+1<=4*n+1==c and q0<=R
            assert c>=5 and i*a-d>=m
            count+=1
    print("growing-height parameter checks",count)


if __name__=="__main__":
    quadratic()
    for n in (1,2,3,4,6):
        for t in (0,6):
            example(n,t)
