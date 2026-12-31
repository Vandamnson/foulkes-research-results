"""Exact Schur arithmetic for products of symmetric or exterior powers."""
from collections import Counter
from functools import lru_cache
from itertools import product


@lru_cache(None)
def compositions(size, rank):
    if rank == 1:
        return ((size,),)
    return tuple((k, *tail) for k in range(size+1)
                 for tail in compositions(size-k,rank-1))


def partitions(size, rank, top=None):
    if not size:
        yield ()
    elif rank>0:
        for i in range(min(size,top or size), (size-1)//rank, -1):
            for t in partitions(size-i, rank-1, i):
                yield (i,*t)


def transpose(lam):
    return tuple(sum(x>=i for x in lam) for i in range(1,max(lam,default=0)+1))


def pieri(lam, width, rank):
    stop = lam+(0,)*(rank-len(lam))
    for tail in product(*(range(stop[i],stop[i-1]+1) for i in range(1,rank))):
        x = sum(lam)+width-sum(tail)
        if x>=stop[0]:
            yield tuple(y for y in (x,*tail) if y)


def add_power(out, char, scale, step, width, rank):
    """Expand char times p_step[h_width] by straightening alternants."""
    for lam, m in char.items():
        if step==1:
            for part in pieri(lam,width,rank):
                out[part] += scale*m
            continue
        base = tuple(x-i for i,x in enumerate(lam+(0,)*(rank-len(lam))))
        for c in compositions(width,rank):
            y = [x+step*j for x,j in zip(base,c)]
            if len(set(y)) < rank:
                continue
            sign = 1
            for i in range(1,rank):
                j = i
                while j>0 and y[j]>y[j-1]:
                    y[j-1], y[j] = y[j], y[j-1]
                    j -= 1
                    sign = -sign
            out[tuple(z+i for i,z in enumerate(y) if z+i)] += sign*m*scale


def multiples(start, count, width, rank, exterior=False):
    """All products start * h_j[h_width] or start * e_j[h_width]."""
    terms = [start]
    for j in range(1,count+1):
        col = Counter()
        for step in range(1,j+1):
            sign = -1 if exterior and step%2==0 else 1
            add_power(col,terms[j-step],sign,step,width,rank)
        assert all(x>=0 and x%j==0 for x in col.values())
        terms.append({lam:x//j for lam,x in col.items() if x})
    return terms


def hook_times_exterior(a,v,sym,rank):
    h = Counter()
    add_power(h,sym[v],1,1,a+1,rank)
    h.subtract(sym[v+1])
    assert min(h.values())>=0
    return multiples(+h,a-v,a-1,rank,True)[-1]


def column_term(lam,i):
    tr = transpose(lam)
    return transpose(tuple((tr[k] if k<len(tr) else 0)+1 for k in range(i))
                     + tr[i+1:])


def blocks(a,rank):
    # One extra variable is needed when a column grows by one.
    sym = multiples({():1},a+1,a+1,rank+1)
    S = sym[a]
    T = multiples({():1},a+1,a,rank)[-1]
    terms = {v:hook_times_exterior(a,v,sym,rank+1) for v in range(1,a+1)}
    for lam in partitions(a*(a+1), rank):
        c = transpose(lam)
        contrib = {}
        # q=a(a+1) works for every shape. At i>=max(lam[0],a+2)
        # the required column height is positive and the actual one is zero.
        for i in range(a*(a+1)):
            v2 = a-1+i-(c[i] if i<len(c) else 0)
            if v2%2 or not 2<=v2<=2*a:
                continue
            v = v2//2
            m = terms[v].get(column_term(lam,i),0)
            if m:
                contrib[i-v] = contrib.get(i-v,0)+m
        s,t = S.get(lam,0),T.get(lam,0)
        euler = sum(m*(1 if k%2==0 else -1) for k,m in contrib.items())
        assert euler==t-s, (lam,s,t,euler,contrib)
        yield lam,s,t,contrib


def seeds():
    h = multiples({():1},6,3,3)
    for lam in ((4,4,1),(6,6,3),(4,4,4),(6,6,6)):
        n = sum(lam)//3
        values = []
        for step in range(1,n+1):
            col = Counter()
            add_power(col,h[n-step],1,step,3,3)
            values.append(col[lam])
        assert sum(values)==n and h[n][lam]==1
        print('ternary cubic',lam,values)


def main():
    seeds()
    for a, rank in ((2,2),(3,3),(4,4),(5,5),(6,5),(7,4)):
        count=Counter()
        for lam,s,t,contrib in blocks(a,rank):
            count["shapes"]+=1
            if lam[0]<=a+3:
                assert s<=t
                count["first-row bound"]+=1
                if a%2==0 and lam[0]==a+3 and s:
                    assert not contrib.get(1)
            if lam==(12,12,6):
                assert (s,t,contrib)==(5,6,{0:46,1:210,2:203,3:38})
            if s:
                count["positive source"]+=1
                if not contrib.get(1):
                    count["diagonal empty"]+=1
            if s>0 and s==t and contrib.get(1):
                count["tie with possible kernel"]+=1
            if lam in ((12,12,6),(22,6,2),(12,6,6,6),(10,4,4,2),(8,4)):
                print('sample',lam,s,t,dict(sorted(contrib.items())))
        print('a',a,'height at most',rank,dict(sorted(count.items())))


if __name__=='__main__':
    main()
