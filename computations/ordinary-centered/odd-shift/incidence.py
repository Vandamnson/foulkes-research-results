"""Diagonal moments, negative root dimensions and overlap in the exchange count."""
from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement,product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-window"))
from pivots import rank


def act(i,j,support):
    ans=Counter()
    for a,v in support.items():
        if j in a and i not in a:
            s=a-{j}
            sign=(-1)**sum(min(i,j)<k<max(i,j) for k in s)
            ans[s|{i}]+=sign*v
    return ans


def check(support,x,stats):
    k=len(x)
    h=len(next(iter(support)))
    total=sum(v*v for v in support.values())
    assert all(0<sum(v*v for a,v in support.items() if i in a)<total for i in range(k))
    def weight(a):
        return sum(x[i] for i in a)
    target=weight(next(iter(support)))
    assert all(weight(a)==target for a in support)
    # On negative entries impose annihilation by B and its adjoint.
    rows=[]
    for i,j in combinations(range(k),2):
        f=act(i,j,support)
        g=act(j,i,support)
        assert not sum(c*support.get(a,0) for a,c in f.items())
        if x[i]==x[j]:
            continue
        if x[i]>x[j]:
            f,g=g,f
        rows.append({(d,tuple(sorted(a))):c for d,r in enumerate((f,g)) for a,c in r.items()})
    roots=len(rows)-rank(rows)
    groups=defaultdict(list)
    for i in range(k):
        groups[tuple(i in a for a in support)].append(i)
    groups=[frozenset(v) for v in groups.values()]
    E=sum(x[i]!=x[j] for g in groups for i,j in combinations(g,2))
    neg,zero=0,0
    outputs=set()
    two=0
    for g in groups:
        if len(g)<2:
            continue
        p=[a for a in support if g<=a]
        q=[a for a in support if not g&a]
        assert max(len(a-b) for a,b in product(p,q))>=3
        if len(g)==2 and len({x[i] for i in g})==2:
            two+=1
            outputs.add(p[0]-g if weight(g)>0 else q[0]|g)
    if two:
        stats["pairs"]+=1
        if len(outputs)<two:
            stats["collision"]+=1
    # Compute the affine rank using a common origin.
    base=next(iter(support))
    r=rank([{i:int(i in a)-int(i in base) for i in range(k)}
            for a in outputs|set(support)])
    assert two<=r<=len(outputs)+len(support)-1
    low,mid,high=[[weight(a)-target for a in combinations(range(k),l)]
                  for l in (h-2,h,h+2)]
    neg=sum(w<0 for w in mid)
    zero=mid.count(0)
    assert roots<=neg+E
    for u in (0,1,2):
        if not u and not any(x):
            continue
        other=sum(w<0 for w in low)+sum(w-4*u<0 for w in high)
        middle=neg+zero-1 if u else 2*neg
        assert other+middle>neg+E>=roots,(x,u,neg,zero,E)
        stats["directions"]+=1
    stats["tests"]+=1
    stats["max roots"]=max(roots,stats["max roots"])


def samples(k,h):
    stats=Counter()
    choices=list(map(frozenset,combinations(range(k),h)))
    for x in combinations_with_replacement(range(-2,3),k):
        layers=defaultdict(list)
        for a in choices:
            layers[sum(x[i] for i in a)].append(a)
        for layer in layers.values():
            # Pairwise distances at least four ensure diagonal moments.
            fam=[]
            for a in layer:
                if all(len(a-b)>=2 for b in fam):
                    fam.append(a)
            if len(fam)<2 or len(set().union(*fam))<k or set(fam[0]).intersection(*fam):
                continue
            check(dict.fromkeys(fam,1),x,stats)
    assert stats["tests"]>0
    print("k h",k,h,sorted(stats.items()))


if __name__=="__main__":
    for k,h in [(6,3),(7,3),(7,4),(8,4),(9,3),(9,5)]:
        samples(k,h)
    stats=Counter()
    blocks=[frozenset((2*j,2*j+1)) for j in range(4)]
    support={a|b:1 for a,b in combinations(blocks,2)}
    for m in (-1,0,1):
        for diff in combinations_with_replacement(range(4),4):
            check(support,tuple(t for d in diff for t in (m-d,m+d)),stats)
    assert stats["collision"]>0
    print("paired four-subsets",sorted(stats.items()))
    # One pair with two positions on each side realized in superposition.
    # The two rows of the sign matrix are orthogonal, as are its columns.
    fam={frozenset(t+(i,j)):(-1)**((i%2)*(j%2)) for t in ((0,1),(2,3))
         for i in (4,5) for j in (6,7)}
    stats=Counter()
    for m,a,b in product((-1,0,1),range(3),range(3)):
        check(fam,(m-a,m+a,m-b,m+b,0,0,2,2),stats)
    print("off-diagonal cancellations",sorted(stats.items()))
