"""Direct orbit and decoding tests for Section 8, including repeated levels."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb
from random import Random

assert __debug__
rng=Random(30122026)
report=Counter()


def groups(rows,fixed=()):
    ans={}
    for i,row in enumerate(rows):
        key=(row,i if i in fixed else -1)
        ans.setdefault(key,set()).add(i)
    return frozenset(frozenset(v) for v in ans.values())


def lower(x):
    return int(x<3)


def encode(beta,unmarked):
    rows=[]
    n=Counter()
    for x in beta:
        rows.append((x,lower(x)+n[x]))
        n[x]+=1
    for x,p in unmarked:
        assert p>=lower(x)
        rows.append((x,p+n[x]))
    return rows


def decode(beta,observed):
    n=Counter()
    left=list(sorted(observed))
    for x in beta:
        key=x,lower(x)+n[x]
        assert left.count(key)==1
        left.remove(key)
        n[x]+=1
    return sorted((x,p-n[x]) for x,p in left)


def check(beta,rows):
    after=encode(beta,rows)
    assert groups(after)==groups([(0,0),(0,0)]+list(rows),(0,1))
    assert decode(beta,after)==sorted(rows)
    assert min(x+5*u for x,u in after)>=3
    report["ordered marks"]+=1
    if beta[0]==beta[1]:
        report["coincident marks"]+=1
    if len(set(rows))<len(rows):
        report["repeated pairs"]+=1


data=[(x,lower(x)+i) for x in range(6) for i in range(2)]
for beta in product(range(6), repeat=2):
    for rows in combinations_with_replacement(data,4):
        check(beta,rows)


def cost(gamma,offset,entries):
    beta=tuple(x+u for x,u in zip(gamma,(offset[0],offset[1])))
    return sum(n for x,n in entries.items() if x in beta)

for trial in range(256):
    q=rng.randint(4,14)
    ell=rng.randint(48,90)
    gamma=(rng.randrange(9),rng.randrange(9))
    e=(rng.randrange(8),rng.randrange(8))
    entries=list(range(3,ell+1))
    rng.shuffle(entries)
    rows=[(x,0) for x in entries[:ell-8]]
    rows.extend((rng.randrange(11),rng.randint(1,3)) for _ in range(5))
    T=sum(v for x,v in rows)
    freq=Counter(x for x,v in rows)
    extra=len(rows)-len(freq)
    places=[(u,(ell+sum(e)-u)%q) for u in range(q)]
    pair=min(places,key=lambda u:cost(gamma,u,freq))
    beta=tuple(x+u for x,u in zip(gamma,pair))
    assert cost(gamma,pair,freq)*q<=2*(q+extra)
    new=encode(beta,rows)
    R=(ell+sum(e)-sum(pair))//q
    assert q*R==ell+sum(e)-sum(pair)
    J=T+R-sum(v for x,v in new)
    if J<1:
        continue
    single=[i for i,(x,v) in enumerate(new)
            if v==0 and freq[x]==1 and x not in beta]
    assert len(single)>=J
    for _ in range(12):
        out=list(new)
        changed=rng.sample(single,J)
        for i in changed:
            x,v=out[i]
            out[i]=x,v+1
        assert sum(v for x,v in out)==T+R
        assert groups(out)==groups([(0,0),(0,0)]+rows,(0,1))
        observed=list(out)
        rng.shuffle(observed)
        before=decode(beta,observed)
        change_values={new[i][0] for i in changed}
        available={x for x,v in before if v==1 and freq[x]==1 and x not in beta}
        assert change_values<=available and comb(len(available),J)<=comb(T+R,J)
        assert sorted((x,v-int(x in change_values)) for x,v in before)==sorted(rows)
        report["extra degree reversals"]+=1

# Check each edge and each incoming multiplicity on complete small set systems.
for width in range(6,13):
    for t in range(3):
        for j in range(1,3):
            hits=Counter()
            for old in combinations(range(width),t):
                rest=sorted(set(range(width))-set(old))
                for extra in combinations(rest,j):
                    hits[tuple(sorted(old+extra))]+=1
                    report["subset edges"]+=1
            assert len(hits)==comb(width,t+j)
            assert set(hits.values())=={comb(t+j,j)}
            if width>=3*(t+j):
                assert comb(width-t,j)>=2**j*comb(t+j,j)

for key,value in sorted(report.items()):
    print(key,value)
