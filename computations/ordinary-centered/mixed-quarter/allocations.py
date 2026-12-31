"""Test the assignments, filling and recovery in Sections 8-9.

The random profiles test the inventory of degrees. They need not lie
in nonzero highest-weight spaces. No asymptotic onset is assumed.
"""
from collections import Counter
from itertools import product
from random import Random


def rows(w,g,f,C):
    d = w-g
    out = {}
    occupied = {(3,0,0),(4,0,0)} if w==1 else {(4,0,4),(5,0,3),(6,0,2)}
    for i in range(2 if w==1 else d+1,C+1):
        for u in (range(i+1) if d else (i,)):
            if w==1:
                p = min(i+1,C)
                h = 0
                assert p-u<=1
            elif g==2:
                p = i+2 if i<=C-2 else i
                h = 2 if i==1 else 0
            else:
                shifted = i<f+7 or (i,u)==(f+7,f+6)
                p = i+int(shifted)
                h = 3-u if p==3 else (p-u)%2
                if (p,u,h) in occupied:
                    h += 2
            key = p,u,h
            assert key not in occupied and 3<=p<=C
            assert p-w >= min(f,i-d) and p-w<=i-d
            if w==2:
                assert 0<=h<=3
                if p==3:
                    assert h==3-u
                else:
                    assert h in range(p-u,-1,-2)
            occupied.add(key)
            out[i,u] = key
    if w==1:
        for u in range(1,C-1):
            assert (u+2,u,0) not in occupied
    return out


def fills(w,R,z):
    if w==1:
        assert z==0
        return [
            Counter({(3,0,0):(R-3*y)//2,(4,0,0):y})
            for y in range(4) if R>=3*y and (R-3*y)%2==0]
    correction = {0:(), 1:(-3,2), 2:(-2,), 3:(-3,)}[abs(z)]
    if z<0:
        correction = tuple(-a for a in correction)
    assert z+sum(correction)==0
    c3,c2 = (sum(abs(a)==h for a in correction) for h in (3,2))
    sols = []
    for y in range(4):
        rem = R-3*c3-4*c2-6*y
        if rem>=0 and rem%4==0:
            sols.append(Counter({(4,0,4):rem//2,(5,0,3):c3+2*y,(6,0,2):c2}))
    return sols


def torus(t,dests):
    weight = t%2
    for (p,u,h),count in sorted(dests.items()):
        if count%2:
            weight += -h if weight>0 else h
    assert abs(weight)<=3
    return weight


def trial(rng,w,g,f,C,mapping):
    d = w-g
    profile = Counter()
    for _ in range(28):
        i = rng.randint(2 if w==1 else d+1,C)
        u = rng.randint(0,i) if d else i
        # When d=0, i=1 has only m=0 after the slice.
        m = 0 if i==1 else rng.randint(0,min(f,i-d))
        profile[i,u,m] += rng.randint(1,3)
    e = 0
    if w==1:
        e = rng.randrange(0,(C-1)**2)
        if e:
            profile[1,1,0] = e
    keys = Counter()
    for (i,u,m),count in profile.items():
        if (i,u)==(1,1) and w==1:
            continue
        p,v,h = mapping[i,u]
        assert v==u and m<=p-w
        keys[p,v,h,m] += count
    if w==1:
        full,rem = divmod(e,C-2)
        if full:
            keys[C,C-2,0,0] += full
        if rem:
            keys[rem+2,rem,0,0] += 1
    targets = Counter()
    for (p,u,h,m),count in keys.items():
        targets[p,u,h] += count
    U0 = sum((i-d)*x for (i,u,m),x in profile.items())
    nu = sum(u*x for (i,u,m),x in profile.items())
    assert nu==sum(u*x for (p,u,h),x in targets.items())
    overhead = (e+C-3)//(C-2)
    r = f+40+overhead+rng.randrange(50)
    if d:
        r += max(0,U0-nu)
    t = nu+3+r-U0 if d else 0
    assert t>=0
    U = U0+g*r-d
    assert w*d-t+nu+w*r==U  # c-b=d
    R = U-sum((p-w)*x for (p,u,h),x in targets.items())
    assert R>=g*r-d-overhead and R>=f+32
    z = torus(t,targets)
    if w==2:
        assert (z-R)%2==0
    options = fills(w,R,z)
    assert len(options)>=2 and options[0]!=options[1]
    reverse = {a:b for b,a in mapping.items()}
    for opt in options:
        assert not (set(opt)&set(targets))
        assert sum((p-w)*x for (p,u,h),x in opt.items())==R
        recover = Counter()
        for (p,u,h,m),count in keys.items():
            if w==1 and p-u==2:
                assert m==0 and u>0
                recover[1,1,0] += u*count
            else:
                s,v = reverse[p,u,h]
                recover[s,v,m] += count
        assert recover==profile
    return e,overhead,z


def main():
    rng = Random(217311)
    for w,g in [(1,1),(2,1),(2,2)]:
        out,weights = Counter(),Counter()
        for f in range(2 if w==1 else 1,21):
            for C in (f+11,f+12,f+35):
                mapping = rows(w,g,f,C)
                out["assignments"] += len(mapping)
                for _ in range(12):
                    e,blocks,z = trial(rng,w,g,f,C,mapping)
                    out["tests"] += 1
                    out["linear positions"] += e
                    out["compressed blocks"] += blocks
                    weights[z] += 1
        print("floor",w,"gap",g,dict(sorted(out.items())))
        print("weights",dict(sorted(weights.items())))
    checks = 0
    for R,z in product(range(32,801),range(-3,4)):
        if (z-R)%2==0:
            assert len(fills(2,R,z))>=2
            checks += 1
    print("binary weight and cost checks",checks)


if __name__ == "__main__":
    main()
