"""Direct differentiation after expanding all two-column minors over Z."""
from collections import Counter
from functools import cache
from itertools import permutations,product
from math import prod
from ranks import powers
assert __debug__

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def change(m,indices,step):
    b=list(m)
    for i in indices:
        b[i]+=step
    return tuple(b)

def inc(v,m,c):
    v[m]+=c
    if not v[m]:
        del v[m]

@cache
def expand(p):
    if sum(p)==0:
        return {(0,)*6:1}
    k=next(i for i in range(3) if p[i])
    t=expand(change(p,(k,),-1))
    u=(k+1)%3
    v=(k+2)%3
    out=Counter()
    for m,c in t.items():
        inc(out,change(m,(u,3+v),1),c)
        inc(out,change(m,(v,3+u),1),-c)
    return dict(out)

def substitute(v):
    out=Counter()
    for m,c in v.items():
        for b,t in expand(m[:3]).items():
            inc(out,b+m[3:],c*t)
    return out

def diff(v,terms):
    out=Counter()
    for m,c in v.items():
        for sign,where in terms:
            t=c*sign*prod(m[i] for i in where)
            if t:
                inc(out,change(m,where,-1),t)
    return out

det=[((-1)**sum(i>j for s,i in enumerate(r) for j in r[s+1:]),
      tuple(3*i+j for i,j in enumerate(r))) for r in permutations(range(3))]
trace=[(1,(i,3+i)) for i in range(3)]

def multiply(v):
    out=Counter()
    for m,t in v.items():
        for _,where in trace:
            inc(out,change(m,where,1),t)
    return out

def check(d):
    n=0
    for p,w in product(powers(3,d-1),powers(3,d-2)):
        Q={p+w:1}
        H=multiply(Q)
        a=diff(Q,trace)
        b=multiply(diff(a,trace))
        for m,t in a.items():
            inc(b,m,t*(4*d-2))
        assert b==diff(diff(H,trace),trace)
        v=diff(substitute(H),det)
        assert v=={m:(d+1)*t for m,t in substitute(diff(H,trace)).items()}
        assert diff(v,det)=={m:d*(d+1)*t for m,t in substitute(b).items()}
        n+=1
    print('d',d,'monomials Q',n,'single and double determinant identities agree',flush=True)

if __name__=='__main__':
    for d in range(3,9):
        check(d)
