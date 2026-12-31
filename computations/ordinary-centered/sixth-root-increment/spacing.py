"""Total-step spacing in interlacing chains. Run with Python 3 and assertions.

This test is self-contained. It checks the predicted fiber bound in two
ways, by enumerating one-step inputs and by decoding entire transformed
chains. An old chain, a fixed lower record and staggered choices are allowed
to collide with distinct old chains and choices.
"""
from collections import Counter
from itertools import product
from math import comb, prod
from random import Random

rng = Random(310127)


def vectors(n, budget):
    if n == 0:
        yield ()
    else:
        for a in range(budget+1):
            for v in vectors(n-1, budget-a):
                yield (a,)+v


def pair_options(a,b,L,e):
    """Recover old decrements on one active pair from observed decrements."""
    return [(a-x,b-L+x) for x in range(0,L+1,e) if a>=x and b>=L-x]


def fibers():
    cases = inputs = outputs = tight = 0
    for k,s,J in [(1,3,2),(2,1,2),(2,2,2),(2,5,2),(3,2,1),
                  (3,5,1),(3,8,1),(4,3,1),(4,4,1),(4,7,1)]:
        e=1+s//k
        L=2*J*e
        seen = Counter()
        for d in vectors(2*k,s):
            for xs in product(range(0,L+1,e), repeat=k):
                increments = tuple(v for x in xs for v in (x,L-x))
                obs = tuple(a+b for a,b in zip(d,increments))
                seen[obs]+=1
        for obs,num in seen.items():
            q=(sum(obs)-k*L-sum(z%e for z in obs))//e
            assert 0<=q<k
            assert num<=comb(2*k+q-1,q)<=comb(3*k,k)<=2**(3*k)
            options=[pair_options(obs[2*j],obs[2*j+1],L,e) for j in range(k)]
            assert num==prod(map(len,options))<=2**q
        peak=max(seen.values())
        tight+=int(peak==2**(k-1))
        cases+=1
        inputs+=sum(seen.values())
        outputs+=len(seen)
    print('single-step cases',cases,'inputs',inputs,'outputs',outputs,
          'cases attaining 2^(k-1)',tight)


def step(A,B):
    assert len(A)==1+len(B)
    return tuple(a-b for a,b in zip(A,tuple(B)+(0,)))


def interlaces(chain):
    assert chain[0]==[]
    for i in range(1,len(chain)):
        A,B=chain[i],chain[i-1]
        assert len(A)==i and A[-1]>=0
        assert all(a>=x>=b for a,b,x in zip(A,A[1:],B))
    return [sum(step(A,B)) for A,B in zip(chain[1:],chain)]


def new_walk(ell,J,e):
    # Sample an interior path directly by preserving a reachable remainder.
    L=2*J
    xs=[0]
    rem=(ell-2)*J
    for j in range(1,ell-1):
        left=ell-2-j
        x=rng.randint(max(0,rem-L*left),min(L,rem,j*J-sum(xs)))
        xs.append(x)
        rem-=x
    assert rem==0
    xs.append(L)
    return [(e*x,e*(L-x)) for x in xs]


def schedules(k,m,Q,ell,J,e):
    out=[]
    for u in range(k):
        w=[(0,0)]*(u*ell)
        for _ in range(Q):
            w.extend(new_walk(ell,J,e))
        w.extend([(0,0)]*(m-len(w)))
        assert len(w)==m
        out.append(w)
    return out


def problem(k,Q,ell,s,J,extra,layout,collision=False):
    m=(Q+k-1)*ell+extra
    assert Q==m//ell-k+1
    p=2*k+(layout%2)
    r=p+(layout//2)
    n=m+r
    e=1+s//k
    E=2*(31*(n-1)-36)
    D=Q*ell*J*e
    if layout==0:
        heights=[p]*(n-3)
    elif layout==1:
        heights=[p if i%2 else 2 for i in range(n-3)]
    elif layout==2:
        heights=[r]*(n-3)
    else:
        heights=[p]+[rng.randint(2,r) for _ in range(n-4)]
    demand=Counter()
    for h in heights:
        demand[h]+=E
    demand[p]+=D
    # The optional tail tests the padded last decrement at each upper step.
    top=[0]*r+[int(s>0 and not collision)]*m
    floor=[0]*r
    for j in range(r-1,-1,-1):
        floor[j]=top[j+1]+demand[j+1]+int(demand[j+1]>0)
        slack=m*s if (collision or j==0) else rng.choice([0,0,1,m*s])
        top[j]=floor[j]+slack
    cursor=top[:]
    widths=list(zip(heights,[E]*(n-3)))+[(p,D)]
    rng.shuffle(widths)
    intervals=[]
    for h,w in widths:
        intervals.append((cursor[h],w))
        cursor[h]+=w
    intervals.sort()
    assert all(c+w<=d for (c,w),(d,v) in zip(intervals,intervals[1:]))
    kappa=[sum(E for h in heights if j<h) for j in range(n)]
    return m,p,r,e,E,D,heights,top,floor,intervals,kappa


def upper_input(top,r,m,s,floor):
    out=[top]
    for _ in range(m):
        A=out[-1]
        B=A[:-1]
        for _ in range(rng.randint(0,s-A[-1])):
            choices=[j for j in range(r) if B[j]>max(floor[j],A[j+1])]
            if not choices:
                break
            B[rng.choice(choices)]-=1
        out.append(B)
    return out


def lower_input(mu,intervals):
    ends=sorted({x for c,w in intervals for x in (c,c+1,c+w,c+w+1)})
    out=[mu]
    while out[-1]:
        A=out[-1]
        B=[]
        for a,b in zip(A,A[1:]):
            allowed=[z for z in ends if b<=z<=a]
            B.append(rng.choice(allowed+[a,b,rng.randint(b,a)]))
        out.append(B)
    return out[::-1]


def compress(low,p,k,D,E,kappa,intervals):
    r=len(low)-1
    n=len(kappa)
    def g(x):
        return sum(min(w,max(x-c,0)) for c,w in intervals)
    def inverse(y):
        # An entry outside the selected intervals is uniquely determined.
        x=y
        for c,w in intervals:
            if x>c:
                x+=w
        return x
    record={(i,j):x for i,A in enumerate(low) for j,x in enumerate(A)
            if any(c<x<=c+w for c,w in intervals)}
    loss=[[g(x) for x in A] for A in low]
    assert max(interlaces(loss))<=D+(n-3)*E
    assert loss[-1]==[z+D*(j<p) for j,z in enumerate(kappa[:r])]
    out=[[x-g(x)+D*(j<p-2*k) for j,x in enumerate(A)] for A in low]
    interlaces(out)
    back=[[record.get((i,j),inverse(x-D*(j<p-2*k))) for j,x in enumerate(A)]
          for i,A in enumerate(out)]
    assert back==low
    return out,record


def transform(upper,low,paths,kappa,p,k,Q,ell,e,J,s,D):
    """Check actual fibers locally. Verify reconstruction from side symbols."""
    m=len(upper)-1
    r=len(low)-1
    n=m+r
    top=upper[0]
    L=2*J*e
    old=low+upper[-2::-1]
    wt=interlaces(old)
    assert max(wt[r:])<=s
    red=kappa[:]
    up=[]
    for t,A in enumerate(upper):
        up.append([x-z for x,z in zip(A,red)])
        if t<m:
            for u,path in enumerate(paths):
                j=p-2*u-2
                x,y=path[t]
                assert x+y==L*int(u<=t//ell<u+Q)
                assert x%e==y%e==0
                red[j]+=x
                red[j+1]+=y
    assert all(z-a==D*(p-2*k<=j<p) for j,(z,a) in enumerate(zip(red,kappa)))
    assert up[-1]==[x-red[j] for j,x in enumerate(low[-1])]
    states=[]
    peak=1
    # Each observed step fixes residues on the 2k paired positions and
    # exact decrements elsewhere. Recording only the per-pair option gives
    # a side alphabet of size at most 2^(k-1) per step.
    for t in range(m):
        observed=step(up[t],up[t+1])
        d=step(upper[t],upper[t+1])
        assert all(x==y for j,(x,y) in enumerate(zip(observed,d))
                   if not p-2*k<=j<p)
        assert all((x-y)%e==0 for x,y in zip(observed,d))
        q=sum(v//e for v in d[p-2*k:p])
        assert q<=s//e<k
        assert comb(2*k+q,2*k)<=comb(3*k,k)<=2**(3*k)
        count=1
        indexes=[]
        for u in range(k):
            j=p-2*u-2
            a,b=observed[j:j+2]
            cost=L*int(u<=t//ell<u+Q)
            opts=pair_options(a,b,cost,e)
            indexes.append(opts.index(d[j:j+2]))
            count*=len(opts)
        assert count<=2**q
        peak=max(peak,count)
        states.append(indexes)
    # Reconstruct using output, top and the side symbols alone.
    recovered=[top]
    moves=[[] for _ in range(k)]
    for t,indexes in enumerate(states):
        d=list(step(up[t],up[t+1]))
        for u,index in enumerate(indexes):
            j=p-2*u-2
            a,b=d[j:j+2]
            cost=L*int(u<=t//ell<u+Q)
            x,y=pair_options(a,b,cost,e)[index]
            d[j:j+2]=[x,y]
            moves[u].append((a-x,b-y))
        row=[x-y for x,y in zip(recovered[-1],d)]
        assert row.pop()==0
        recovered.append(row)
    assert recovered==upper and moves==paths
    return up,wt,peak


def chains():
    cases=records=overlap=multiple=ambiguous=0
    reducing=set()
    for k,Q,ell,s,J,extra,layout in product((1,2,4),(1,3),(4,8),
                    (0,1,3,8),(1,3),(0,1),range(5)):
        args=problem(k,Q,ell,s,J,extra,layout)
        m,p,r,e,E,D,heights,top,floor,intervals,kappa=args
        reducing.add(e)
        upper=upper_input(top,r,m,s,floor)
        low=lower_input(upper[-1],intervals)
        newlow,rec=compress(low,p,k,D,E,kappa,intervals)
        paths=schedules(k,m,Q,ell,J,e)
        changed,wt,peak=transform(upper,low,paths,kappa,p,k,Q,ell,e,J,s,D)
        assert changed[-1]==newlow[-1]
        new=newlow+changed[-2::-1]
        newwt=interlaces(new)
        assert sum(wt)-sum(newwt)==sum(kappa)
        assert all(w-v<=max(D,k*2*J*e) for v,w in zip(wt,newwt))
        cases+=1
        records+=len(rec)
        overlap+=int(p in heights)
        multiple+=int(len(set(heights))>1)
        ambiguous+=int(peak>1)
    print('chain cases',cases,'records',records,'walk and graph at same height',
          overlap,'multiple graph heights',multiple)
    print('spacings',sorted(reducing),'chains with ambiguous local decodings',
          ambiguous)


def collisions(k,e,Q):
    """Many valid old chains and walk choices with one common output."""
    s=k*e-1
    assert e<=k and 1+s//k==e
    ell,J=4,1
    m,p,r,e,E,D,heights,top,floor,intervals,kappa=problem(
                k,Q,ell,s,J,0,3,collision=True)
    assert p in heights
    u0=k-1
    # At interval u0, the first k-1 pairs are active. Their two middle
    # steps can be exchanged independently by moving e old boxes.
    assert Q>=k
    all_steps=schedules(k,m,Q,ell,J,e)
    outputs=set()
    originals=set()
    oldweights=set()
    peaks=set()
    for bits in product((0,1),repeat=k-1):
        paths=[path[:] for path in all_steps]
        t0=u0*ell+1
        d=[[0]*r for _ in range(m)]
        for u,bit in enumerate(bits):
            j=p-2*u-2
            x=bit*e
            paths[u][t0:t0+2]=[(x,2*e-x),(2*e-x,x)]
            d[t0][j:j+2]=[e-x,x]
            d[t0+1][j:j+2]=[x,e-x]
        upper=[top]
        for v in d:
            B=upper[-1][:-1]
            for j,z in enumerate(v):
                B[j]-=z
            upper.append(B)
        if not originals:
            low=lower_input(upper[-1],intervals)
            newlow,record=compress(low,p,k,D,E,kappa,intervals)
        assert upper[-1]==low[-1]
        changed,wt,peak=transform(upper,low,paths,kappa,p,k,Q,ell,e,J,s,D)
        assert changed[-1]==newlow[-1]
        interlaces(newlow+changed[-2::-1])
        outputs.add(tuple(map(tuple,changed)))
        originals.add(tuple(map(tuple,upper)))
        oldweights.add(tuple(wt))
        peaks.add(peak)
    assert len(oldweights)==len(outputs)==1
    assert len(originals)==2**(k-1) and peaks=={2**(k-1)}
    print('k',k,'spacing',e,'old chains',len(originals),
          'old weights',len(oldweights),'new chains',len(outputs),
          'peak step options',max(peaks))


if __name__=='__main__':
    fibers()
    chains()
    for k,e in ((2,1),(2,2),(3,1),(4,3),(6,6),(8,2)):
        collisions(k,e,k)
