"""Independent capped multiplicities for the first marked row and small gaps."""
from boundary import boundary,centered,ins,pleth
from collections import Counter
from itertools import combinations_with_replacement

assert __debug__

def source(a,b,t):
    if min(t)<0 or tuple(sorted(t,reverse=True))!=t:
        return 0
    return pleth(a,b,tuple(j for j in t if j),0)

def run(a,b):
    c=Counter()
    for x in range(b+1):
        B=b+x
        for r in range(a-1):
            for t in combinations_with_replacement(range(1,b-x+1),r):
                q=max(t,default=0)
                nu=t[::-1]
                A=a*b-B-sum(nu)
                if A<B or (x and A-B>=a-1):continue
                j=source(a,b,(A,B)+nu)-source(a,b-1,(A-a,B)+nu)
                i=centered(a-1,x,nu)
                v=0 if x+q<b or not q else boundary(a,x,nu)
                k=source(a,b-1,(B-1,A-a+1)+nu)
                assert i-v-k==j,(a,b,B,nu,i,v,k,j)
                if x==0:
                    sigma=tuple(b-w for w in reversed(nu+(0,)*(a-2-len(nu))) if w<b)
                    rank=ins(a-1,sigma) if b%2 else i
                    assert rank==j
                    if q<b:
                        assert i-j==int(b%2 and nu==(b-1,)*(a-2))
                    c['B=b']+=1
                if A-B<a-1:
                    c['short gap']+=1
                c['labels']+=1
                c['failed lifts']+=k
                c['total']+=j
    print((a,b),dict(c))

if __name__=='__main__':
    for a in range(4,8):
        for b in range(a-2,a+2):
            run(a,b)
