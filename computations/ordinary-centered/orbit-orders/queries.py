"""Check simultaneous queries by enumerating matchings and within-block orders."""
from itertools import combinations,permutations,product
from collections import Counter
from math import factorial,prod
assert __debug__


def exponent(q,ell,i,r,n):
    j=r-i
    return 1+(q+1)*j*j+(1-((n>>j)&1) if 0<=j<ell else 0)


def optimal(q,ell,blocks,j,words):
    rows=tuple(i+j for i in blocks)
    def value(perm):
        return sum(exponent(q,ell,i,r,n) for i,r,n in zip(blocks,perm,words))
    cost=value(rows)
    assert cost==len(blocks)*(1+(q+1)*j*j)+sum(1-((n>>j)&1) for n in words)
    for perm in permutations(rows):
        if perm!=rows:
            assert value(perm)>cost
    return cost


def batch(sizes):
    q=len(sizes)
    ell=(max(sizes)-1).bit_length()
    schedule=[]
    for j in range(ell):
        for n in range(max(sizes)):
            group=tuple(i for i,d in enumerate(sizes) if n<d and (n>>j)&1)
            schedule.append((group,j,n))
    def score(order):
        return sum(optimal(q,ell,I,j,tuple(order[i][n] for i in I))
                   for I,j,n in schedule)
    identity=tuple(tuple(range(s)) for s in sizes)
    scores=Counter(score(order) for order in product(*(permutations(L) for L in identity)))
    assert scores[min(scores)]==1 and min(scores)==score(identity)
    assert sum(scores.values())==prod(factorial(s) for s in sizes)
    print("block sizes, schedules, orders, minimum, multiplicity",
          sizes,len(schedule),sum(scores.values()),min(scores),scores[min(scores)])


def schedules(b,H):
    # Compressed construction at allowed sizes. There is no list of b! permutations.
    assert 100000*b.bit_length()*694<=H*1000 and 2*H<=b
    g=2*(H//64)
    d,rem=divmod(b,2*g)
    q=g//1000
    ell=(d+8).bit_length()
    p=4*(q+ell-1)
    u=p+g
    assert 2<=ell<=q and g<=1100*q and 100*p<=g
    assert 15*b<=d*H<=17*b and d>=32 and g>=2000
    # Block index k<g for V, k>=g for E.
    def length(k):
        return d+int(k<rem)+(8 if k==0 else 4 if k==1 else -1 if 2<=k<=13 else 0)
    def color(k):
        return 2*(k>=g)+k%2
    def D(i):
        return (i,g+(i-1)%g,g+i)
    lengths=[length(k) for k in range(2*g)]
    assert sum(lengths)==b and min(lengths)>=d-1 and max(lengths)<=d+9
    ranks=[sum(length(k) for k in D(i)) for i in range(g)]
    assert ranks[0]>ranks[1]>max(ranks[2:])
    assert min(ranks)>=3*d-1 and max(ranks)<=3*d+11
    offsets=(range(0,16,2),range(1,16,2),range(16,32,2),range(33,48,2))
    used=set()
    for s in range(p):
        c=s//(q+ell-1)
        row=[64*s+i+g*(h>=2) for h,T in enumerate(offsets) if h!=c for i in T]
        assert Counter(map(color,row))==Counter({h:8 for h in range(4) if h!=c})
        assert not used.intersection(row) and max(row)<2*g
        used.update(row)
    assert len(used)==24*p
    assert all(len(used.intersection(D(i)))<=1 for i in range(g))
    for c in range(4):
        assert all(sum(color(k)==c for k in D(i))<=1 for i in range(g))
        available=sum(lengths[k] for k in range(2*g) if k not in used and color(k)!=c)
        assert 2*(available-u)>b
    assert (g//2+q-1)//q<=550
    t2=4*((g//2+q-1)//q)*ell*(d+9)
    # log b >= (bit_length(b)-1)*2/3
    assert t2<=4000*d*(b.bit_length()-1)
    print("b H g d ell q extra rows tests",b,H,g,d,ell,q,p,t2)


if __name__=="__main__":
    count=0
    for q in range(1,7):
        ell=3
        for k in range(1,min(q,4)+1):
            for I in combinations(range(q),k):
                for j in range(ell):
                    # Each active column has an arbitrary new one-hot or all-one code.
                    for codes in product((0,1,2,4,7),repeat=k):
                        optimal(q,ell,I,j,codes)
                        count+=1
    print("active configurations",count)
    for sizes in ((2,3,4),(3,3,3,3),(4,4,4),(2,3,4,5)):
        batch(sizes)
    for args in ((4_000_000,2_000_000),(20_000_013,2_000_001),
                 (2**44,4_000_000),(2**70,6_000_000)):
        schedules(*args)
