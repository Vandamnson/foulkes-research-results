"""Match every minor to a strictly later block, including the two-color block."""
from collections import Counter
from random import Random
assert __debug__


def test(q,rng,mode):
    m=q+1+((q+1)%2)
    k=rng.randrange(35*m,45*m)
    deg=[2 if mode==0 else rng.randint(2,5) for _ in range(k)]
    M=sum(deg)
    g=M*19//94
    b=M-g
    b+=b%2
    tall=[]
    used=Counter()
    # Fill g boxes below the first row, respecting all initial degrees.
    # In mode 0 every nonrich site still has one singleton left.
    if mode==0:
        tall=[(2*i,2*i+1) for i in range(g)]
        used.update(range(2*g))
    else:
        budget=g
        while budget:
            h=min(rng.randint(2,7),budget+1)
            sites=rng.sample(range(k),h)
            if any(used[i]>=deg[i] for i in sites): continue
            tall.append(tuple(sites))
            used.update(sites)
            budget-=h-1
    rich=[i for i in range(k) if deg[i]-used[i]>=2]
    poor=[i for i in range(k) if deg[i]-used[i]<2]
    assert len(rich)>=2*m
    rng.shuffle(rich)
    rng.shuffle(poor)
    ordered=rich+poor
    loc={x:i for i,x in enumerate(ordered)}
    s=2*m+k%m
    assert (b-k-s)%2==0 and b-k-s>=12*q+2*m
    blocks=[m]*((k-s)//m)+[2*s]
    if q>2: blocks+=[12*q,b-k-s-12*q]
    else: blocks+=[b-k-s]
    label=[j for j,h in enumerate(blocks) for _ in range(h)]
    minors=tall+[(i,) for i,x in enumerate(deg) for _ in range(x-used[i]-int(loc[i]<m))]
    assert len(label)==b and len(minors)==M-g-m
    deadlines=sorted((max(label[loc[i]] for i in a) for a in minors),reverse=True)
    for used_count,j in enumerate(deadlines):
        assert label[b-1-used_count]>j
    return len(poor),s


if __name__=="__main__":
    rng=Random(124)
    samples=[]
    for q in range(2,13):
        for i in range(90):
            samples.append(test(q,rng,i%2))
    print("assignments",len(samples),"minimum nonrich",min(p for p,s in samples),
          "mixed block half sizes",sorted({s for p,s in samples}))
