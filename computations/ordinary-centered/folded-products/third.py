"""Finite supplement for the third occupied site above the base."""
import sys
from collections import Counter
sys.path.insert(0,"../odd-exterior")
from gaussian import G,mul,diff,test

def product(*args):
    v=Counter({0:1})
    for a in args:
        out=Counter()
        for i,b in v.items():
            for j in range(1-a,a,2):out[i+j]+=b
        v=out
    return v

def match(n,B):
    k=B-1
    S=n+B-1
    c=product(n+1,n,k)
    use=product(n+1,k+B)
    out=Counter({i:2*w for i,w in c.items()})
    assert max(use)<=2*S
    for j,w in use.items():
        if j:out[j+(-S if j>0 else S)]-=2*w
        else:
            out[-S]-=w
            out[S]-=w
    assert min(out.values())>=0 and all(out[j]==out[-j] for j in out)
    print("matching",n,B,"radius",max(out),"minimum doubled surplus",min(out.values()))

def verify(v,f,x,y):
    s=v+f+4
    k=2*v-2*f-5
    def D(t):
        a=mul(G(s+x,y),G(s,x+t))
        b=mul(G(s+y,x),G(s,y+t))
        return diff(a,b)
    pos=mul(mul(G(2,v-1),(1,)*k),D(2))
    neg=mul(mul((1,)*(v+1),(1,)*(k+f+4)),D(1))
    val=diff(pos,neg)
    test(val)

if __name__=="__main__":
    match(7,6)
    match(10,8)
    counters=Counter()
    for P in (5,7,9,11):
        for v in range(3,53):
            for f in range(1,53):
                K=3*(f+3)-2*v
                if K>0 and (K!=1 or f>=5):continue
                if v+f+2+P>=53:continue
                for x in range(1,(P-1)//2):
                    y=P-2-x
                    assert y>x
                    verify(v,f,x,y)
                    counters[P]+=1
    print("direct paired comparisons",sorted(counters.items()))
