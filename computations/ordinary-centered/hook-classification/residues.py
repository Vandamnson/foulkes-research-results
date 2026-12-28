"""The two four-factor quotients. On each residue class the degree is at most two."""
from math import comb
import sys
sys.path.insert(0,"../hook-coefficients")
from check import original

def H(B):
    a=[1]
    for i in B:
        b=[0]*(len(a)+12-i)
        for k,v in enumerate(a):
            for j in range(k,len(b),i):
                if j-k<12:b[j]+=v
        a=b
    def h(n):
        if n<0:return 0
        return sum(a[j]*((n-j)//12+2)*((n-j)//12+1)//2
                   for j in range(n%12,len(a),12))
    return h

def nonnegative(f):
    # Check coefficients in the bivariate binomial basis of total degree <= 2.
    for i in range(3):
        for j in range(3-i):
            value=sum((-1)**(i+j-u-v)*comb(i,u)*comb(j,v)*f(u,v)
                      for u in range(i+1) for v in range(j+1))
            assert value>=0,(i,j,value)

def small(x,I,B):
    h=H(B)
    def delta(t,u):
        return h(t+u)-sum(h(u-a) for a in I)+int(x==2 and u==t+3)
    def middle(t):
        if x==1:return -int(t%2==0)
        return -((t+2)//6)-int(t%6==2)
    for t in range(1,80):
        c=original(t,x,5-x)
        assert len(c)==2*t+4
        for i in range(1,len(c)):assert c[i]-c[i-1]==delta(t,i-t)
        assert all(c[j]>=c[j-1] for j in range(1,len(c)-1))
        assert c[-1]-c[-2]==middle(t)
        assert c[-2]-c[-3]==t//2+1
    for r in range(12):
        for t in (8+r,20+r,32+r):
            assert delta(t,t+3)==middle(t)
            assert delta(t,t+2)==t//2+1
        for i in range(1,6):
            nonnegative(lambda a,b:delta(8+r+12*a,i))
        for l in range(12):
            def f(a,b):
                u=6+r+12*a
                return delta(u-2+l+12*b,u)
            nonnegative(f)
    print("x",x,"direct through t=79, residue checks",12*(12+5))

if __name__=="__main__":
    small(1,(1,3,4,6),(1,2,4))
    small(2,(1,2,5,6),(2,2,3))
    for t,x,y in ((2,3,4),(2,4,5),(2,5,6),(2,6,7),(4,1,6),(4,5,6)):
        c=original(t,x,y)
        v=[c[-j]-c[-j-1] for j in (1,2,3)]
        if x in (3,4):assert v[1]==-1 and min(v[0],v[2])>=1
        else:assert v[0]<0 and v[1]+v[0]>=0
        print((t,x,y),"multiplicities at 0,2,4",*v)
