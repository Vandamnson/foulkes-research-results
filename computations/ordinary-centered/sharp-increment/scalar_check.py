"""Scalar identities by horizontal strips, full standardization and partitions."""
from collections import Counter
from functools import lru_cache
from math import ceil, isqrt, log, pi, sqrt
from pair_check import shapes, boxes, standard, maj, interlaces

LIMIT, MAXRANK = 28, 8


def shift_add(a,b,t):
    for i in range(len(a)-t):
        a[i+t] += b[i]


def series(parts,k):
    a = [1]+[0]*k
    for t in parts:
        shift_add(a,a,t)
    return a


def hooks(nu):
    return [w-j+sum(x>j for x in nu[i+1:])
            for i,w in enumerate(nu) for j in range(w)]


def specialized(nu):
    n = sum(i*w for i,w in enumerate(nu))
    out = [0]*(LIMIT+1)
    shift_add(out,series(hooks(nu),LIMIT),n)
    return out


def horizontal_tables(labels):
    # At each level, add all possible horizontal strips with that letter.
    pred = {nu:[eta for eta in labels if interlaces(nu,eta) and eta!=nu]
            for nu in labels}
    table = {nu:[int(not nu)]+[0]*LIMIT for nu in labels}
    out = []
    for i in range(LIMIT+1):
        nxt = {nu:v[:] for nu,v in table.items()}
        for nu in labels:
            for eta in pred[nu]:
                shift_add(nxt[nu],table[eta],i*(sum(nu)-sum(eta)))
        out.append(nxt)
        table = nxt
    return out


@lru_cache(None)
def penalty(m,d):
    # Count Q_d for possibly negative d using the exact first part.
    out = [0]*(LIMIT+1)
    out[max(0,-d)] += 1
    bounded = [[1]+[0]*LIMIT for _ in range(m)]
    for j in range(1,LIMIT+1):
        for i in range(1,m):
            shift_add(bounded[i],bounded[i-1],j)
        shift_add(out,bounded[m-1],j+max(0,j-d))
    return out


def scalar_checks():
    labels = [nu for t in range(MAXRANK+1) for nu in shapes(t)]
    tables = horizontal_tables(labels)
    full = tables[-1]
    hook_n = slide_n = rank_n = step_n = 0
    for nu in labels:
        m = sum(nu)
        if not m: continue
        assert full[nu]==specialized(nu)
        base = series(range(1,m+1),LIMIT)
        trial = [0]*(LIMIT+1)
        stats = Counter()
        for T in standard(boxes(nu)):
            shift_add(trial,base,maj(T))
            desc = [i for i in range(1,m) if T[i][0]>T[i-1][0]]
            stats[sum(m-i for i in desc),len(desc)] += 1
        assert full[nu]==trial
        hook_n += 1
        down = [mu for mu in labels if sum(mu)==m-1 and interlaces(nu,mu)]
        for j in range(LIMIT):
            cost = sum(full[mu][j] for mu in down)
            pos = j+isqrt(2*j)+1
            if pos<=LIMIT:
                assert cost<=full[nu][pos]
                slide_n += 1
        if m<MAXRANK:
            margin = nu[0]-(nu[1] if len(nu)>1 else 0)
            if margin>=1:
                high = full[(nu[0]+1,)+nu[1:]]
                upper = full[nu][:]
                shift_add(upper,upper,margin+1)
                assert all(x<=y for x,y in zip(high,upper))
                rank_n += 1
        for e in range(1,9):
            total = [0]*(LIMIT+1)
            for (v,tau),w in stats.items():
                shift_add(total,[x*w for x in penalty(m,e-tau)],v)
            # Compare the same series with (1-z) times the sum of
            # semistandard characters at successive finite alphabets.
            alt = [0]*(LIMIT+1)
            for u in range(LIMIT+1):
                shift_add(alt,tables[min(e+u,LIMIT)][nu],u)
            assert total==[x-(alt[i-1] if i else 0) for i,x in enumerate(alt)]
            for k in range(min(m*e//2,LIMIT)+1):
                assert full[nu][k]>=total[k]
                step_n += 1
    print("principal specializations",hook_n,"slide bounds",slide_n,
          "rank bounds",rank_n)
    print("finite sums in the binary string range",step_n)


def transposed(m,d,limit):
    # Count Q_d by the number of parts >= 2 in the transposed construction.
    counts = [[0]*(limit+d+1) for _ in range(d+1)]
    counts[0][0] = 1
    for j in range(2,m+2):
        for i in range(j,limit+d+1):
            for t in range(d+1):
                counts[min(d,t+1)][i] += counts[t][i-j]
    return [sum(counts[t][k+t] for t in range(d+1))
            for k in range(limit+1)]


def gain_checks():
    count = 0
    for m in range(1,14):
        for d in range(13):
            assert penalty(m,d)==transposed(m,d,LIMIT)
            count += 1
    print("penalties from two partition counts",count)
    print("K m d X with positive baseline, h times least relative gain")
    for K in (48,96,192,384):
        h = sqrt(6*K)/pi
        m,d = ceil(1.5*h*log(h)),ceil(3*h)
        a = series(range(1,m+1),K)
        q = transposed(m,d,K)
        assert all(a[x-1]>=a[x]-q[x]>=0 for x in range(1,K+1))
        ratios = [(a[x-1]-a[x]+q[x])/a[x-1] for x in range(1,K+1)]
        assert min(ratios)>0
        print(K,m,d,len(ratios),"%.5f"%(h*min(ratios)))


if __name__=="__main__":
    assert __debug__
    scalar_checks()
    gain_checks()
