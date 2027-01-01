#!/usr/bin/env python3
"""Deterministic local checks for Proof.md. Uses only the standard library.

The tests exercise finite identities, orbit counts, and degree budgets.
The chosen finite parameters do not estimate a theorem onset.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from random import Random

F = Fraction
rng = Random(20270101)

def partitions(n,d,left=None):
    if d == 1:
        if left is None or n <= left:
            yield (n,)
        return
    for i in range((n+d-1)//d, min(left if left is not None else n,n)+1):
        for tail in partitions(n-i,d-1,i):
            yield (i,)+tail

def casimir(mu):
    return sum(x*(x+len(mu)-1-2*i) for i,x in enumerate(mu))

def suffix():
    cnt = 0
    for d in range(2,8):
        for l in range(20):
            for u in partitions(l,d):
                for v in product(*(range(u[i+1],u[i]+1) for i in range(d-1))):
                    b = sum(u)-sum(v)
                    q = tuple(a-b0 for a,b0 in zip(v,u[1:]))
                    lhs = casimir(u)-casimir(v)-b*b-(d-1)*b+sum(v)
                    rhs = 2*sum(x*(b-v[j]+1+j) for j,x in enumerate(q))
                    rhs += sum(q)**2 + sum(x*x for x in q)
                    assert lhs == rhs and lhs >= 0 and lhs % 2 == 0
                    assert u[0] == b+sum(q)
                    cnt += 1
    print("interlacing Casimir tests",cnt)

def change(a,p,i,j):
    b = [list(v) for v in a]
    b[p][i] += 1
    b[p][j] -= 1
    return tuple(map(tuple,b))

def cross_expectation():
    cnt = 0
    for d in range(2,6):
        for m in (1,2,3,4,6):
            for n in range(2,7):
                for rep in range(70):
                    # Pick two adjacent terms and add further ones.
                    def comp():
                        c = Counter(rng.randrange(d) for _ in range(m))
                        return tuple(c[i] for i in range(d))
                    i,j = sorted(rng.sample(range(d),2))
                    x = comp()
                    if x[j] > 0:
                        y = change((x,),0,i,j)[0]
                    else:
                        y = comp()
                    a = (x,y)+tuple(comp() for p in range(n-2))
                    # Give colors to enforce a smaller stabilizer.
                    colors = tuple(rng.randrange(3) for _ in a)
                    multiset = Counter(zip(a,colors))
                    diag = sum(v[j]*(v[i]+1) for v in a)
                    off = 0
                    direct = 0
                    for p,v in enumerate(a):
                        if v[j] == 0:
                            continue
                        b = change(a,p,i,j)
                        for z,w in enumerate(b):
                            if w[i] > 0:
                                c = change(b,z,j,i)
                                if Counter(zip(c,colors)) == multiset:
                                    # On a returning two-step path
                                    # the normalized square roots
                                    # multiply to this integer.
                                    assert v[j]*(v[i]+1) == w[i]*(w[j]+1)
                                    direct += v[j]*(v[i]+1)
                            if p != z and b[p] == a[z] and colors[p] == colors[z]:
                                off += v[j]*a[z][i]
                    assert direct == diag + off
                    cnt += 1
    print("stabilized monomial exchange tests",cnt)

def pair_tests():
    cnt = 0
    for n in range(2,8):
        permutations0 = list(permutations(range(n)))
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                for diff in (-2,-1,1,2):
                    p = F(sum(order[i]-order[j] == diff
                              for order in permutations0),factorial(n))
                    assert p <= F(1,n-1)
                    cnt += 1
    print("ordered adjacency frequencies",cnt)

def round_up(n,d):
    return -(-n//d)

def correction_test():
    count = 0
    for d in range(2,8):
        for _ in range(5000):
            a = rng.randrange(50,500)
            b = a+rng.randrange(1,8)
            target = sorted((rng.randrange(2,20)*a for i in range(d)),reverse=True)
            current = sorted((rng.randrange(2,18)*a for i in range(d)),reverse=True)
            orig = sum(current)
            charges = 0
            for j in range(1,d):
                excess = max(0, current[j-1]-current[j]-target[j-1]+target[j])
                if not excess:
                    continue
                s = j+1
                v = (-excess)%s
                L = excess+v
                t = s*round_up(max(b,10*(s+3)*L),b*s)
                assert L <= F(t*b,10*(s+3)) and (L-t*b)%s == 0
                rho = (j*L+b*t)//s
                charges += j*v + b*t
                current = [x + (rho-excess if i<j else rho if i==j else 0)
                           for i,x in enumerate(current)]
                assert all(x>=y for x,y in zip(current,current[1:]))
                assert current[j-1]-current[j] == target[j-1]-target[j]
                assert sum(current) == orig + charges
                count += 1
            assert all(x-y<=z-w for x,y,z,w in zip(current,current[1:],target,target[1:]))
    print("rank-by-rank correction and parity tests",count)


def annular():
    n=checks=0
    for d,t,c in product(range(2,8),range(1,8),range(3,20)):
        r=d-1
        nt,n2,n3,lim=[comb(j*t+r,r) for j in (1,2,3,c)]
        p=n2-nt
        mx=(lim-n2+p-1)//p
        assert mx<=(c+1)**r
        for _ in range(30):
            old=sorted(rng.sample(range(lim),min(70,lim)))
            grps=defaultdict(list)
            for i in old:
                if i<n2:
                    pos,col=i,0
                else:
                    k,h=divmod(i-n2,p)
                    pos,col=nt+h,k+1
                grps[pos].append((i,col))
            ex=set(rng.sample(sorted(grps),min(len(grps),(n3-n2)//mx,7)))
            exc=sorted(i for pos in ex for i,col in grps[pos] if col)
            rec={n2+h:i for h,i in enumerate(exc)}
            out={}
            for pos in grps:
                for i,col in grps[pos]:
                    if pos in ex and col:
                        j,k=n2+exc.index(i),0
                    else:
                        j,k=pos,col
                    assert j<n3 and j<=i and (j,k) not in out
                    ii=rec[j] if j in rec else j if k==0 else n2+(k-1)*p+j-nt
                    assert i==ii
                    out[j,k]=ii
                    checks+=1
            n+=1
    print("Annulus assignments and recovered old tags",n,checks)

def nested():
    n=0
    for b in range(4,10):
        for low in range(1,b):
            for jcount in range(low+1):
                J=set(range(jcount))
                I=set(range(low))
                U=rng.randrange(2,20)
                for R in combinations(range(jcount,b),low-jcount):
                    II=J.union(R)
                    base={i:rng.randrange(U) for i in I-J}
                    survives=all(base[i]+U*(i not in II)<U for i in I-J)
                    assert survives==(I==II)
                    n+=1
    print("Equal-size nested detector tests",n)

def ceildiv(a,b):
    return (a+b-1)//b

def budgets():
    # Separate scales artificially to exercise rank corrections on
    # unequal profiles. This does not estimate limiting thresholds.
    a=10**280
    k=10**112
    den=10**60
    C=10**40
    cases=0
    for d,g,f,e0 in product(range(2,8),(1,2,80),range(7),(-10**28,-110,-1,0,1,101)):
        b=a+g
        klist=[[k]*d,[10**(4*(d-j))*k for j in range(d)],
               [10**20*k]*2+[k]*(d-2),[10**12*k]+[k]*(d-1),
               [(d-i)*k for i in range(d)],[(d-i+1)*k for i in range(d)],
               [10**12*k]*(d-1)+[k]][f]
        Tlist=[v//den for v in klist]
        T,Tlast=Tlist[1],Tlist[-1]
        theta=Fraction(1000*d-1,1000*d)
        sizes=[int((theta-Fraction(100*i,den))*v)
                        for i,v in enumerate(Tlist[1:],2)]
        assert 100*prod(sizes)>98*prod(Tlist[1:])
        s=max(range(2,d+1),key=lambda j:klist[j-1]-(klist+[0])[j])
        gap=klist[s-1]-(klist+[0])[s]
        assert (d-1)*gap>=klist[1]
        U=s*ceildiv(4*T,s)
        V=100*d*d*U
        E=e0*(a if e0<0 else T)
        q=a-E
        low=Counter({v:a//klist[0] for v in [0,1,g,3*T-1,3*T,V+4*T-1,
                V+4*T,C*T-1] if v>=max(E+g,0)})
        li=sum(low.values())
        lj=sum(w for z,w in low.items() if z<V+4*T)
        inner=b-li
        outer=b-lj
        G=(inner*U+outer*V)//s
        assert G*s==inner*U+outer*V
        assert (s-1)*U*inner*10*(s+3)<=V*outer
        assert 4*G<=(1-theta)*a*gap
        D_marks=[3*a//10-li]+[a-li]*(g-1)
        assert min(D_marks)>=a//5
        target=[a*(j+1)-G*(i<s) for i,j in enumerate(klist)]
        active=a-d-li
        bulk,rem=divmod(a*sum(klist)-sum(D_marks)
                          -sum(z*u for z,u in low.items()),active)
        assert bulk>=C*T and bulk<=a
        regs=Counter({bulk:active-rem,bulk+1:rem})
        mreg={z:int(theta*z+100*d*T) for z in regs}
        ms=sum(mreg[z]*r for z,r in regs.items())
        ms+=sum(min(z,3*T)*r for z,r in low.items())
        tail=[int((theta-Fraction(100*i,den))*a*v)
                             for i,v in enumerate(klist[1:],2)]
        cur=[ms-sum(tail)]+tail
        assert all(x>=y for x,y in zip(cur,cur[1:]))


        tcost=0
        wedge=[0]*d
        for j in range(1,d):
            ex=max(0,cur[j-1]-cur[j]-target[j-1]+target[j])
            if ex==0: continue
            v=(-ex)%(j+1)
            r=ex+v
            t=(j+1)*ceildiv(max(inner*Tlast,10*(j+4)*r),inner*(j+1))
            assert inner*t>=10*(j+4)*r
            rho=(j*r+inner*t)//(j+1)
            cur=[w+(rho-ex if i<j else rho if i==j else 0)
                                 for i,w in enumerate(cur)]
            tcost+=t
            wedge=[w+v*(i<j) for i,w in enumerate(wedge)]
            assert sum(cur)==ms+tcost*inner+sum(wedge)
        assert all(x-y<=z-w for x,y,z,w in zip(cur,cur[1:],target,target[1:]))
        F=d*ceildiv(Tlast,d)
        h=d+g
        c=F//(10000*d**4)
        H=c*ceildiv(max(0,F+U+V+tcost+2*d*d-E),c)
        Q=c*active-H
        assert d*H//c<=active
        assert H==0 or min(regs)-E>=H+c
        assert E+H>=V+4*T and min(regs)-c>=V+4*T
        charges=F+U+V+tcost
        remregs={z:z-d*c-mreg[z]-charges for z in regs}
        remmarks=[v-charges for v in D_marks]
        remanchors=[E+H-charges-v for v in wedge]
        remlow={z:z-min(z,3*T)-V*(z>=V+4*T) for z in low}
        assert min(remregs.values())>=0 and min(remmarks)>=0
        assert min(remanchors)>=d and min(remlow.values(),default=0)>=0
        total=sum(remregs[z]*r for z,r in regs.items())+sum(remmarks)
        total+=sum(remanchors)+sum(remlow[z]*r for z,r in low.items())
        residual=sum(target)-d*target[-1]-sum(cur)+d*cur[-1]
        u=d*(target[-1]-q-cur[-1])-inner*F-d*Q
        assert total==residual+u
        assert 2*u>=(1-theta)*d*a*klist[-1]
        l=(2*d+1)*b+(u-(2*d+1)*b)%(2*d)
        detpairs=(u-l)//(2*d)
        assert detpairs>=sum((remlow[z]//2)*r for z,r in low.items())
        tag=(d-1)*(l+d*Q+inner*h)
        assert (tag-inner*(F-h))%d==0
        assert 10*(d+3)*tag<=inner*(F-h)
        cases+=1
    print("Detector, corrections, distributed transfer and residual degrees",cases)


def det(a):
    """Bareiss determinant, with no singular leading minors in the tests."""
    a = [list(row) for row in a]
    last = 1
    for i in range(len(a)-1):
        p = a[i][i]
        assert p
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                v = p*a[j][k]-a[i][k]*a[j][i]
                assert v % last == 0
                a[j][k] = v // last
        last = p
    return a[-1][-1]

def projective():
    tested = 0
    for d in (2,3,4):
        n = d+3
        # Avoid moment-curve tuples, whose cross ratios can lose
        # all dependence on the first d-2 chosen directions.
        a = [[1] + rng.sample(range(3,10**6), d-1) for i in range(n)]
        @lru_cache(None)
        def bracket(ids):
            return det([[a[i][j] for j in range(d)] for i in ids])
        def ratio(ids):
            sub = ids[:d-2]
            i,j,k,l = ids[d-2:]
            return F(bracket(sub+(i,j))*bracket(sub+(k,l)),
                     bracket(sub+(i,k))*bracket(sub+(j,l)))
        for p in permutations(range(n)):
            if tuple(range(n)) == p:
                continue
            moved = next(i for i in range(n) if p[i] != i)
            ids = tuple(j for j in range(n) if j != moved)
            assert ratio(ids) != ratio(tuple(p[j] for j in ids))
            tested += 1
    print("nonidentity direction-filter substitutions", tested)

def replace_at(a,j,b):
    return a[:j]+(b,)+a[j+1:]

def operator(vector, donors, u):
    for k,i in enumerate(donors):
        result = Counter()
        for a,c in vector.items():
            result[a] -= k*u[i]*c
            for j,x in enumerate(a):
                if x == i:
                    for b,v in enumerate(u):
                        result[replace_at(a,j,b)] += c*v
        vector = {a:c for a,c in result.items() if c}
    return vector

def simultaneous(a, donors, u):
    weights = Counter(donors)
    choices = [list(combinations([j for j,x in enumerate(a) if i == x],h))
               for i,h in weights.items()]
    result = Counter()
    for sets in product(*choices):
        positions = sum(sets, ())
        for replacements in product(range(len(u)), repeat=len(positions)):
            b = list(a)
            for j,x in zip(positions,replacements):
                b[j] = x
            result[tuple(b)] += prod(u[x] for x in replacements)
    multiplier = prod(factorial(h) for h in weights.values())
    return {b:c*multiplier for b,c in result.items() if c}

def coefficient_test():
    count = 0
    for h in ((0,0), (0,1), (0,0,1), (0,1,0), (1,0,0)):
        u = (2, -1, 3)
        for n in range(1,6):
            for a in product(range(3),repeat=n):
                assert simultaneous(a,h,u) == operator({a:1},h,u)
                count += 1
    # Ordered disjoint donor groups with two occurrences each and
    # cross-group coefficients zero, but shared non-donor direction.
    ua,ub = (1,-2,0,0,1),(0,0,3,1,-1)
    words = list(set(permutations((0,1,2,3,4))))
    for a in words:
        v = operator(operator({a:1},(0,1),ua),(2,3),ub)
        assert v == operator(operator({a:1},(2,3),ub),(0,1),ua)
    print("coefficient identities",count,"disjoint group tests",len(words))

def assignments(total, d):
    if d == 1:
        yield (total,)
        return
    for first in range(total+1):
        for tail in assignments(total-first, d-1):
            yield (first,)+tail

def dominates(rho, w):
    return all(sum(rho[:i]) >= sum(w[:i]) for i in range(1, len(w)+1))

def slot_bound():
    # All candidate LR triples detected by a necessary weight condition,
    # including triples with zero coefficient.
    count = 0
    for d in (2,3,4):
        for i,j in product(range(7),repeat=2):
            for sigma in partitions(i,d):
                for rho in partitions(j,d):
                    for w in assignments(j,d):
                        if not dominates(rho,sorted(w,reverse=True)):
                            continue
                        chi = tuple(x+y for x,y in zip(sigma,w))
                        if chi!=tuple(sorted(chi,reverse=True)):
                            continue
                        for m,n in [(0,1),(1,9),(1,2),(9,10),(1,1)]:
                            u = m*n*casimir(sigma)+(n-m)*n*casimir(rho)
                            u -= m*(n-m)*casimir(chi)
                            v = sum((n*x-(n-m)*y)**2
                                    for x,y in zip(sigma,chi))
                            assert u>=v
                            count += 1
    print("Slot discrepancy and Casimir bounds",count)

def interlace(x,y):
    # x covers y by a horizontal strip at successive ranks.
    return len(x)==len(y)+1 and all(a>=c>=b
                                     for a,b,c in zip(x,x[1:],y))


def terminal_pieri():
    count = 0
    for d in range(1,6):
        for n in range(8):
            for mu in partitions(n,d):
                for j in range(6):
                    R=mu[0]+j
                    for xi in partitions(n+j,d):
                        inside=all(x>=y for x,y in zip(xi,mu))
                        horizontal=inside and all(x<=y for x,y in zip(xi[1:],mu))
                        assert interlace((R,)+mu,xi)==horizontal
                        count += 1
    print("Terminal interlacing versus Pieri",count)

def rectangular():
    # The sizes below test tag recovery on rectangular blocks with
    # complete color lists, even when some tags are exceptional.
    count = losses = 0
    for d in (2,3,4,5):
        r=d-1
        sides={1:[50000],2:[240,200],3:[35,37,40],4:[15,15,15,15]}[r]
        N=prod(sides)
        N0=9*N//10
        flags=Counter(rng.randrange(N) for _ in range(N//2))
        # Average over shifts has exact cost even for repeated tags.
        shifts=[rng.randrange(N) for _ in range(50)]
        good=[]
        for j in shifts:
            w=sum(count*((i+j)%N//N0) for i,count in flags.items())
            if 100*w<=12*sum(flags.values()):
                good.append(j)
        assert good
        times=[rng.randrange(1000) for _ in range(N)]
        # Non-asymptotic small example with three batches and terminal group.
        groups=defaultdict(list)
        shift=good[0]
        for i,t in enumerate(times):
            color=(i+shift)%N//N0
            batch=0 if t<300 else 1 if t<800 else 2
            if t>=990 and color==0:
                batch=3
            groups[batch,color].append(i)


        ex=set(rng.sample(list(flags),30))
        decoder={}
        roles={}
        start=0
        for batch in range(4):
            for color in range(2):
                for index,i in enumerate(groups[batch,color]):
                    if i in ex:
                        continue
                    position=start+index
                    key=(position,color)
                    if key in decoder:
                        raise AssertionError("duplicate position-color")
                    decoder[key]=i
                    assert roles.setdefault(position,batch)==batch
            start+=max(len(groups[batch,0]),len(groups[batch,1]))
        for i in sorted(ex):
            decoder[start,0]=i
            start+=1
        assert 100*start<98*N
        assert sorted(decoder.values())==list(range(N))
        count+=N
        # Check direction-wise block errors, including unequal sides.
        for _ in range(2000):
            for j in range(2,d+1):
                theta=F(1000*d-1,1000*d)-F(j,10000)
                t=rng.randrange(5,2000)
                tp=int(theta*t)
                index=rng.randrange(0,10**6)
                x=index*t+rng.randrange(t)
                y=index*tp+rng.randrange(tp)
                assert -2*t-F(x,t)<=y-theta*x<=t
                losses+=1
    print("Role and tag recovery",count,"rectangular rounding tests",losses)

if __name__=="__main__":
    rectangular()
    annular()
    slot_bound()
    terminal_pieri()
    suffix()
    cross_expectation()
    pair_tests()
    correction_test()
    nested()
    budgets()
    projective()
    coefficient_test()
