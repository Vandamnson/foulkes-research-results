"""Exact finite differences for the two multiplicity bounds in Proof.md."""
from itertools import product
from collections import Counter
from functools import cache
from partner import terms, direct


@cache
def coefficients():
    p=[1]+[0]*1000
    for r in (1,2,3):
        for _ in range(2):
            for i in range(r,len(p)):p[i]+=p[i-r]
    return p


def F(t,w,v,mode):
    p=coefficients()
    if not mode:
        return sum(x*p[n] for (i,j,z),x in t.items()
                         if (n:=i*w+j*v+z)>=0)
    return sum(x*((p[n-1] if n else 0)-p[n]) for (i,j,z),x in t.items()
               if (n:=i*w+(2*j+1)*v+z)>=0)


def differences(lst):
    a=[]
    while lst:
        a.append(lst[0])
        lst=[v-u for u,v in zip(lst,lst[1:])]
    return a


def test(k,mode,bound=12):
    # w >= 1-k. Use t = v or v/2.
    def cases():
        for side in (0,1):
            for a,b in product(range(bound+6),repeat=2):
                u=(a>=bound)
                y=(b>=bound)
                w=1-k+a+b*side
                v=a+b*(1-side)
                yield w,v,[(1,1)]*u+[(side,1-side)]*y
    num=Counter()
    minima=[]
    for w,v,dirs in cases():
        special=w==1-k
        assert not special or all(i==0 for i,j in dirs)
        t=terms(k,special)
        if dirs:
            for i,j,h in t:
                if mode:j=2*j+1
                c=i*w+j*v+h
                slopes=[i*u+j*y for u,y in dirs]
                assert ((min(slopes)>=0 and c>=-10)
                        or (max(slopes)<=0 and c<=-1)
                        or not any(slopes)),(k,mode,w,v,i,j,h,c,dirs)
        def diff(w,v,dirs):
            if not dirs:return [F(t,w,v,mode)]
            i,j=dirs[0]
            vals=[diff(w+i*6*l,v+j*6*l,dirs[1:]) for l in range(7)]
            out=[]
            for col in zip(*vals):
                seq=differences(col)
                assert seq[-1]==0
                out.extend(seq)
            return out
        d=diff(w,v,dirs)
        assert d[0]>=1 and min(d)>=0,(w,v,dirs,d)
        minima.append(d[0])
        num[len(dirs)]+=1
    print("k",k,"test",mode,"charts by dimension",sorted(num.items()),"minimum",min(minima))


if __name__=='__main__':
    for k in (0,1):
        for w in range(1-k,5):
            for v in range(7):
                H=direct(k,w,v)
                t=terms(k,w==1-k)
                assert F(t,w,v,0)==H[v]-H[v+2]
                if not v%2:
                    assert F(t,w,v//2,1)==2*H[2]-H[0]-H[4]
        for m in (0,1):test(k,m,12)
