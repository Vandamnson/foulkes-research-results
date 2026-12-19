"""Linear operators before eliminating contractions.
Letters in order x, (y), z, W_1,...,W_l, X_1,...,X_r. A bracket is
a tuple of exponents. Retain [W_i W_j] as ground variables at D=2.
"""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"orthogonal-flags"))
from rotation import vectors,kernel
assert __debug__


class Space:
    def __init__(self,D,sigma,theta):
        self.D = D
        self.h = max(sigma,default=0)
        self.beta = sigma[1:] or (0,)
        self.theta = theta
        self.z = D
        self.w = D+1
        self.p = self.w+len(self.beta)
        self.n = self.p+len(theta)
        self.W = range(self.w,self.p)
        self.X = range(self.p,self.n)
        self.ground = self.bracket(2,0) if D==2 else self.bracket(1)
        self.yy = self.bracket(1,1) if D==2 else None

    def bracket(self,*letters):
        return tuple(letters.count(i) for i in range(self.n))

    def basis(self,j):
        z,p,w = self.z,self.p,self.w
        cap = self.beta+self.theta
        modes = []
        for a in product(*(range(b+1) for b in cap)):
            if not any(a): continue
            s = sum(a[:p-w])
            t = sum(a[p-w:])
            if not t and (self.D==1 or s!=2): continue
            if s>self.D+t: continue
            for b in vectors(self.D+t-s,w):
                v = b+a
                modes.append((v,v[0]-(v[z] if self.D==2 else 0)))
        modes.sort()
        def visit(start,small,left):
            if not any(small):
                if not left: yield ()
                return
            if self.D==1 and left<0: return
            if abs(left)>3*sum(small[p-w:]): return
            for i in range(start,len(modes)):
                v,t = modes[i]
                if any(b>a for a,b in zip(small,v[w:])): continue
                rem = tuple(a-b for a,b in zip(small,v[w:]))
                for seq in visit(i,rem,left-t):
                    yield (v,)+seq
        return [{seq:1} for seq in visit(0,cap,j)]

    def act(self,f,op):
        out = Counter()
        z,w = self.z,self.w
        @cache
        def step(v):
            terms = []
            def term(i,k,q=1,mult=(),contract=False):
                if not v[k] or (contract and not v[i]): return
                a = list(v)
                a[i] += -1 if contract else 1
                a[k] -= 1
                a = tuple(a)
                if not any(a[self.p:]):
                    if a in (self.ground,self.yy):
                        pass
                    elif self.D==2 and not any(a[:w]):
                        mult += (a,)
                    else:
                        return
                else:
                    mult += (a,)
                terms.append((mult,q*v[k]*(v[i] if contract else 1)))
            if op=="R":
                if self.D==1:
                    term(0,z)
                else:
                    term(0,1)
                    term(1,z,-1)
            elif op=="L":
                if any(v[self.p:]):
                    term(w,z)
                    if self.D==2:
                        for i in self.W:
                            term(0,i,-1,(self.bracket(w,i),))
            elif op[0]=="C":
                term(*op[1:],contract=True)
            else:
                term(*op[1:])
            return tuple(terms)
        for seq,val in f.items():
            for v,count in Counter(seq).items():
                rest = list(seq)
                rest.remove(v)
                for extra,q in step(v):
                    out[tuple(sorted(tuple(rest)+extra))] += q*count*val
        return {k:v for k,v in out.items() if v}

    def power(self,f,op,r):
        for _ in range(r):
            f = self.act(f,op)
            if not f: break
        return f

    def calculate(self,j,e,check=False):
        V = self.basis(j)
        dims = [len(V)]
        tests = [('A',i-1,i) for i in (*self.W,*self.X) if i not in (self.w,self.p)]
        if self.D==1:
            tests += [('A',0,i) for i in self.W]
        tests += [('C',i,k) for k in self.X for i in range(self.p)]
        for op in tests:
            V = kernel(V,lambda f:self.act(f,op))
        dims.append(len(V))
        if check:
            for f in V:
                assert self.act(self.act(f,"R"),"L")==self.act(self.act(f,"L"),"R")
        V = kernel(V,lambda f:self.power(f,"R",e+1 if self.D==2 else 1))
        dims.append(len(V))
        V = kernel(V,lambda f:self.power(f,"L",self.h-self.beta[0]+1))
        dims.append(len(V))
        return tuple(dims)


def pair(c,s,t,check=False):
    e = 2+sum(s)-sum(t)
    g = c-e
    source = Space(1,s,t)
    target = Space(2,s,t)
    return (source.calculate(g,e,check),source.calculate(g-1,e,check),
            target.calculate(g-target.h,e,check))


if __name__=="__main__":
    for c,s,t in [(6,(1,),(2,1)),(6,(1,1),(4,)),(6,(2,),(2,)),(6,(3,),(5,)),
                  (8,(3,),(5,)),(10,(3,),(5,)),(8,(2,1),(4,)),(8,(2,1),(3,1))]:
        print(c,s,t,pair(c,s,t,True),flush=True)
