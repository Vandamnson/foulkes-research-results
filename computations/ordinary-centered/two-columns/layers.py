"""Checks for the three-column construction and for larger lower diagrams."""
from collections import Counter
from itertools import product
from math import comb
from random import Random

def transpose(shape):
    return tuple(sum(h >= i for h in shape) for i in range(1,max(shape,default=0)+1))

def contains(target,mu):
    return len(mu)<=len(target) and all(x>=y for x,y in zip(target,mu))

def lr(lam,mu,nu):
    """Literal lattice tableaux in right-to-left, top-to-bottom order."""
    if not contains(lam,mu) or sum(nu)+sum(mu)!=sum(lam):
        return 0
    mu = mu+(0,)*(len(lam)-len(mu))
    cells = [(i,j) for i,n in enumerate(lam) for j in range(n-1,mu[i]-1,-1)]
    used = [0]*len(nu)
    data = {}
    def visit(t):
        if t == len(cells):
            return 1
        i,j = cells[t]
        low = data.get((i-1,j),-1)+1
        high = data.get((i,j+1), len(nu)-1)
        count = 0
        for z in range(low, high+1):
            if used[z]>=nu[z] or (z and used[z]>=used[z-1]):
                continue
            used[z] += 1
            data[i,j] = z
            count += visit(t+1)
            used[z] -= 1
            del data[i,j]
        return count
    return visit(0)

def subshapes(lam, size=0):
    if not lam:
        yield ()
        return
    for n in range(size,lam[0]+1):
        if not n:
            yield ()
        else:
            for t in subshapes(tuple(min(j,n) for j in lam[1:])):
                yield (n,)+t

def occurs(lam,parts):
    if not parts:
        return not lam
    if len(parts)==1:
        return parts[0]==lam
    if len(parts)==2:
        return lr(lam,*parts)>0
    for inner in subshapes(lam):
        if sum(lam)-sum(inner)!=sum(parts[-1]):
            continue
        if lr(lam,inner,parts[-1]) and occurs(inner,parts[:-1]):
            return True
    return False

def check_lower():
    n = 0
    for t,v,s in product(range(7),repeat=3):
        y = min(t,s)
        e = s-y
        f,eps = divmod(t-y,2)
        xs = (v+y+f+eps,y+f,f)
        lam = (t+v+s,t+v,t)
        factors = [(j,j) for j in xs if j] + ([(e+eps,)] if e+eps else [])
        assert occurs(tuple(x for x in lam if x),factors), (lam, factors)
        n += 1
    print("Products in (15) by enumerating LR tableaux on transposes",n)

def check_skew():
    count=0
    for r1 in range(3,11):
        for r2 in range(2,r1+1):
            for c1 in range(2,r1+1):
                for c2 in range(2,min(r2,c1)+1):
                    target = (r1,r2)
                    removed = (c1,c2)
                    choice = tuple(i for i in sorted([r1-c1,r2-c2],reverse=True) if i)
                    assert lr(target,removed,choice) >= 1
                    count += 1
    print("Skew two-column choices in (9)",count)

def arithmetic():
    # Test both branches, including at the change of branch.
    rng = Random(120014)
    cases = Counter()
    for _ in range(12000):
        P = rng.randrange(2,30)
        H = rng.randrange(2,P+1)
        d = rng.choice((1,2))
        a = 10**16+1
        b = a+d
        J = 1000*(P+10)
        L = 10**12
        D = 10**6
        r2 = rng.randrange(100*J+2,a//2)
        variant = rng.randrange(6)
        if variant>=4:
            r2 = a//3 - (3*L if variant==4 else 6*L)
            r1 = r2 + (9*L if variant==4 else 18*L) + D
        elif variant==0:
            r1=b+1+P-r2
        elif variant==1:
            r1=r2+10*L-rng.randint(0,1)
        else:
            r1=rng.randrange(r2,min(b-2,b+1+P-r2)+1)
        lo = max(100*J+1,b-D-r1-r2)
        if r1+r2>b+1+P or r1>b-2 or lo>r2:
            continue
        r3=b-D-r1-r2 if variant>=4 else rng.randrange(lo,r2+1)
        U=r1+r2+r3
        x=max(0,(U-b+2*H+J)//2)
        u=b-J-U-2*H+1+2*x
        assert u>=0 and 100*x<=52*r3
        swap = r1-r2 >=10*L
        c1=r1-x-L*swap
        c2=r2-x-L*(not swap)
        assert c1>=c2>=H
        n0=c1+c2-1
        n3,n4,n5=r3-x,H+x,H+L
        assert n0+n3+n4+n5+u+J==b
        m=rng.randrange(D)
        # Test with upper allowances for both first active parts.
        A1=c1+1+2*((n3+1)//2)+1+n4+3
        A2=c2+1+2*(n3//2)+1+3
        B1=4*(n5-m)+D+1
        B2=D+1
        if swap:
            assert A1-A2 >= B1-B2
            assert A1+B2<=a-L//2 and A2+B1<=a-a//4
        else:
            assert A1+B1<=a-a//8
        assert r1-H-x>=r2-H-x>=r3-H-x>=0
        cases[swap,x>0]+=1
    assert len(cases)==4
    print("Odd-width arithmetic by (swap, positive triple count)",sorted(cases.items()))

if __name__=="__main__":
    assert __debug__
    check_lower()
    check_skew()
    arithmetic()

