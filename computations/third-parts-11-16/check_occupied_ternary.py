"""Check the genuine and reflected parts of occupied ternary slots separately."""
from functools import cache
from check_three_height_one import G, mul, plus, neg, bracket, genuine
from collections import Counter

@cache
def raw(n,m,u): # weight z^u in Sym^n(Sym^m C^3)
    if u<0 or n<0:return {}
    if u==0:return G(n+m,n)
    p=[]
    for i in range(1,min(n,u)+1):
        p.append(mul(G(n-i+m,n-i),pos(i,m,u)))
    return plus(*p)
@cache
def pos(i,m,u,h=1):
    if not i:return {0:1} if not u else {}
    if u<i*h or h>m:return {}
    return plus(*(mul(G(m-h+k,k),pos(i-k,m,u-h*k,h+1)) for k in range(i+1)))
@cache
def slicez(n,m,u):
    return plus(raw(n,m,u),neg(mul(bracket(2),raw(n,m,u-1))),raw(n,m,u-2))
@cache
def K(n,m,u):
    p=slicez(n,m,u)
    return plus(*({i:v*(p.get(k,0)-p.get(k+2,0)) for i,v in bracket(k+1).items()}
                  for k in range(n*m-3*u+1) if p.get(k,0)!=p.get(k+2,0)))
def run():
    if not __debug__:raise RuntimeError('Use assertions')
    count=Counter()
    for n in range(3,13):
        for u in range(n-2):
            for d in range(n-1,n+5):
                assert genuine(K(n,d,u))
                x=plus(mul(bracket(n+1),K(n,d,u)),neg(K(n,d+1,u)))
                assert genuine(x),(n,d,u)
                count['one-step inequalities']+=1
            for a in range(n,n+4):
                for b in range(a+2,a+7,2):
                    z=plus(mul(G(a+b-n,a),K(n,a-1,u)),neg(mul(G(a+b-n,b),K(n,b-1,u))))
                    assert genuine(z),(n,u,a,b)
                    count['even-gap transfers']+=1
    for a in range(3,12):
        for b in range(a+1,a+6):
            for w in range(1,min(a+4,a*b//3)+1):
                for m,n in [(a,b),(b,a)]:
                    z=plus(*(mul(G(n+m-i,m),slicez(i,m-1,w-i)) for i in range(min(w,n)+1)))
                    assert z==slicez(n,m,w),(n,m,w)
                    count['whole recursion identities']+=1
    print(dict(count))
    assert not K(3,2,1) and K(3,3,1)==bracket(1)
    print('One step fails just below the proposed bound at I=3, u=1, d=2.')
if __name__=='__main__':run()
