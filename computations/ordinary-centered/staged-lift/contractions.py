"""Exact bracket calculation with two letters in each of H, Z and X."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product, combinations
from math import factorial as fac, prod
assert __debug__


def poly(items):
    out=Counter()
    for m,v in items:
        out[tuple(sorted(m))]+=v
    return {m:z for m,z in out.items() if z}


def add(*p):
    return poly((m,z) for f in p for m,z in f.items())


def mul(p,q,c=1):
    return poly((a+b,c*x*y) for a,x in p.items() for b,y in q.items())


def mon(*args):
    for a in args: assert sum(a[:4])-sum(a[4:])==2
    return {tuple(sorted(args)):1}


def apply(p,i,offset,sign):
    a,b=offset+i//2,4+i%2
    def terms():
        for m,z in p.items():
            for j,v in enumerate(m):
                w=list(v)
                if sign<0 and not w[a]*w[b]: continue
                w[a]+=sign
                w[b]+=sign
                yield m[:j]+(tuple(w),)+m[j+1:],z*(v[a]*v[b] if sign<0 else 1)
    return poly(terms())


def lower(p,i,offset=0): return apply(p,i,offset,-1)
def Q(p,i): return apply(p,i,0,1)


def all_derivatives(p,limit,offset):
    def rec(f,a,j,left):
        if not f: return
        if j==4:
            yield tuple(a),f
            return
        for t in range(left+1):
            yield from rec(f,a+[t],j+1,left-t)
            f=lower(f,j,offset)
            if not f: break
    yield from rec(p,[],0,limit)


def C_lift(p):
    out=[]
    for m,z in p.items():
        g=[w for w in m if not any(w[2:])]
        f=tuple(w for w in m if any(w[2:]))
        L=sum(min(sum(w[2:4]),sum(w[4:])) for w in f)
        assert len(g)>=L
        for a,D in all_derivatives({f:z},L,2):
            # W polarizations through repeated replacements of unused grounds.
            P=mon(*g)
            times=0
            for i,t in enumerate(a):
                for step in range(t):
                    def replace():
                        for u,c in P.items():
                            for j,w in enumerate(u):
                                if any(w[2:]): continue
                                b=list(w)
                                b[2+i//2]+=1
                                b[4+i%2]+=1
                                yield u[:j]+(tuple(b),)+u[j+1:],F(c,len(g)-times)
                    P=poly(replace())
                    times+=1
            out.append(mul(P,D,F((-1)**times,prod(fac(t) for t in a))))
    return add(*out)


def pair(p,q):
    # Factorial inner product in the symmetrized ordered model.
    return sum(F(z*q[m]*prod(fac(t) for w in m for t in w)*
                 prod(fac(n) for n in Counter(m).values()),fac(len(m)))
               for m,z in p.items() if m in q)


a=(2,0,0,0,0,0)
b=(0,2,0,0,0,0)
u=(1,1,0,0,0,0)
DB={tuple(sorted((a,b))):2,(u,u):-2}


@cache
def dual(r):
    blocks=defaultdict(dict)
    for x in product(range(r+1),repeat=4):
        if sum(x)!=r: continue
        p=DB
        for i,t in enumerate(x):
            for _ in range(t): p=Q(p,i)
        blocks[x[0]+x[1],x[0]+x[2]][x]=p
    result={}
    for block in blocks.values():
        rows=list(block.values())
        gram=[[pair(p,q) for p in rows] for q in rows]
        n=len(rows)
        for j in range(n):
            scale=gram[j][j]
            assert scale>0
            gram[j]=[F(t,scale) for t in gram[j]]
            rows[j]={m:F(z,scale) for m,z in rows[j].items()}
            for i in range(n):
                if i==j: continue
                t=gram[i][j]
                gram[i]=[x-t*y for x,y in zip(gram[i],gram[j])]
                rows[i]=add(rows[i],{m:-t*z for m,z in rows[j].items()})
        for x,p in zip(block,rows):
            result[x]={m:z*pair(DB,DB) for m,z in p.items()}
            for y,q in block.items():
                assert pair(result[x],q)==int(x==y)*pair(DB,DB)
    return result


def B_lift(p,v):
    return add(*(mul(dual(sum(x))[x],q,(-1)**sum(x)) for x,q in all_derivatives(p,v,0)))


def read(p):
    def keep(m):
        for w in m:
            s,t=sum(w[2:4]),sum(w[4:])
            if s and not t or (s,t)==(1,1): return False
        return True
    return {m:z for m,z in p.items() if keep(m)}


def maxpart(p,v):
    return {m:z for m,z in p.items() if
            sum(sum(w[4:]) for w in m if any(w[2:4]))==v}


def test(p,v,name):
    c=C_lift(p)
    assert read(c)==p and all(not lower(c,i,2) for i in range(4))
    y=B_lift(c,max(sum(sum(w[4:]) for w in m) for m in p))
    for offset,i in product((0,2),range(4)):
        assert not lower(y,i,offset)
    z=read(y)
    assert maxpart(z,v)==mul(DB,p)
    assert all(sum(sum(w[4:]) for w in m if any(w[2:4]))<=v for m in z)
    print(name,"terms input, C, CB, read, highest mixed degree",
          len(p),len(c),len(y),len(z),len(maxpart(z,v)))


if __name__=="__main__":
    count=0
    for r in range(5):
        for x,p in dual(r).items():
            for i in range(4):
                y=x[:i]+(x[i]-1,)+x[i+1:]
                assert lower(p,i)==(dual(r-1)[y] if x[i] else {})
                count+=1
    print(count,"dual lowering identities through order 4")
    low=(1,0,1,1,1,0)
    high=(1,2,0,1,1,1)
    equal=(1,1,1,1,1,1)
    test(mon(a,low),1,"short core")
    test(mon(a,high),2,"long core")
    test(mon(a,b,equal),2,"balanced")
    test(mon(a,a,u,low,equal),3,"repeated ground")
    test(mon(a,b,low,high),3,"unequal degrees")
    test(mon(a,b,a,u,equal,equal),4,"two balanced")
    harmonic=B_lift(mon((4,0,0,0,1,1)),2)
    assert harmonic and all(not lower(harmonic,i) for i in range(4))
    assert any(sum(w[4:])==1 for m in harmonic for w in m)
    test(mul(harmonic,mon(a,low)),1,"pure singletons retained")
