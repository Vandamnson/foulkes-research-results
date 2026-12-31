"""Independent scaled tests for interval compression and staggered rows."""
from itertools import accumulate, product
from random import Random
from collections import Counter

rng = Random(20261231)

def valid(rows):
    if len(rows[0]) != 0: return False
    for i, high in enumerate(rows[1:],1):
        if len(high)!=i or high[-1]<0: return False
        if not all(a>=c>=b for a,b,c in zip(high,high[1:],rows[i-1])):
            return False
    return True

def wt(rows):
    return [sum(h)-sum(l) for h,l in zip(rows[1:],rows)]

def chain(n,r,p,s,H,c,trial):
    m = n-r
    top = c+H+m*s+1
    A = [top+(p-1-j)*(trial%2) for j in range(p)]
    A += list(range(r-p,0,-1))+[0]*m
    down = [A]
    while len(A)>r:
        assert not A[-1]
        B = A[:-1]
        for _ in range(s):
            j = rng.choice([j for j,x in enumerate(B) if x>A[j+1]])
            B[j] -= 1
        down.append(B)
        A = B
    while A:
        B=[]
        for j,(u,v) in enumerate(zip(A,A[1:])):
            choices = [v,u,rng.randint(v,u)]
            endpoints = [c,c+1,c+H,c+H+1,c+H//2]
            choices.extend(x for x in endpoints if v<=x<=u)
            x = endpoints[trial%len(endpoints)]
            B.append(x if v<=x<=u and j==p-1 else rng.choice(choices))
        down.append(B)
        A = B
    rows = down[::-1]
    assert valid(rows) and wt(rows)[r:] == [s]*m
    return rows

def collapse(old,r,p,k,H,D,c):
    low = old[:r+1]
    removed = [[min(H,max(x-c,0)) for x in row] for row in low]
    out = [[x-g for x,g in zip(row,loss)] for row,loss in zip(low,removed)]
    assert valid(out) and valid(removed) and sum(wt(removed))==p*H
    record = {(i,j):x for i,row in enumerate(low) for j,x in enumerate(row)
              if c<x<=c+H}
    assert not any(i==r for i,j in record)
    counts = [sum(x>c+H for x in row) for row in low]
    S = [i for i in range(1,r+1) if counts[i]>counts[i-1]]
    assert len(S) == p
    added = sorted(rng.sample(S,p-2*k))
    for i,row in enumerate(out):
        for j in range(sum(u<=i for u in added)):
            row[j] += D
    assert valid(out)
    removed_at = [H*(i in S)+sum(x-c for (u,j),x in record.items() if u==i)
                  -sum(x-c for (u,j),x in record.items() if u==i-1)
                  -D*(i in added) for i in range(1,r+1)]
    assert [a-b for a,b in zip(wt(low),wt(out))]==removed_at
    return out,record,added

def walk(ell,J,s):
    L = 2*J*(s+1)
    pairs = []
    for _ in range(ell//2-1):
        x = rng.randrange(2*J+1)*(s+1)
        pairs.extend((x,L-x))
    rng.shuffle(pairs)
    sums = list(accumulate((L-2*x for x in pairs),initial=0))
    start = sums.index(min(sums))
    xs = [0]+pairs[start:]+pairs[:start]+[L]
    return [(x,L-x) for x in xs]

def forward(old,low,r,p,s,k,Q,ell,J,D0):
    n=len(old)-1
    L=2*J*(s+1)
    m=n-r
    schedules = []
    for u in range(k):
        moves = [(0,0)]*(u*ell)
        for _ in range(Q):
            moves.extend(walk(ell,J,s))
        moves.extend([(0,0)]*(m-len(moves)))
        schedules.append(moves)
    reductions = [D0]*p+[0]*(n-p)
    upper = []
    for h in range(m+1):
        upper.append([x-reductions[j] for j,x in enumerate(old[n-h])])
        if h!=m:
            for u,moves in enumerate(schedules):
                a,b = moves[h]
                reductions[p-2*u-2] += a
                reductions[p-2*u-1] += b
    assert low[-1]==upper[-1]
    out = low+upper[-2::-1]
    assert valid(out)
    for h in range(m):
        expected = L*sum(u<=h//ell<u+Q for u in range(k))
        assert sum(upper[h])-sum(upper[h+1])==s+expected
    return out,schedules

def reverse(out,record,added,r,p,k,D0,D,s,H,c):
    n=len(out)-1
    old = []
    for i,row in enumerate(out[:r+1]):
        zz = []
        for j,x in enumerate(row):
            x -= D*(j<sum(u<=i for u in added))
            z = record.get((i,j),x+H*(x>c))
            zz.append(z)
        old.append(zz)
    upper = [[x+D0*(j<p) for j,x in enumerate(out[n])]]
    moves = [[] for _ in range(k)]
    for i in range(n,r,-1):
        original = []
        extra = []
        for j,y in enumerate(out[i-1]):
            dec = out[i][j]-y
            old_dec = dec%(s+1)
            original.append(upper[-1][j]-old_dec)
            extra.append(dec-old_dec)
        for u in range(k):
            moves[u].append(tuple(extra[p-2*u-2:p-2*u]))
        upper.append(original)
    assert upper[-1]==old[-1]
    return old+upper[-2::-1],moves

def test():
    tests = cases = records = hits = boundary = 0
    for k,Q,ell,J,s,extra,trailing in product((1,2,3),(1,2,4),(4,8,40),
                                              (1,3),(0,1,4),(0,1,2),(0,1)):
        m = (Q+k-1)*ell+trailing
        p = 2*k+(extra==2)
        r = p+extra
        n = m+r
        D0 = 2*(31*(n-1)-36)*(n-3)
        D = Q*ell*J*(s+1)
        H = D+D0
        c = H+10
        cases += 1
        for trial in range(5):
            old = chain(n,r,p,s,H,c,trial)
            low,rec,added = collapse(old,r,p,k,H,D,c)
            out,steps = forward(old,low,r,p,s,k,Q,ell,J,D0)
            got,sched = reverse(out,rec,added,r,p,k,D0,D,s,H,c)
            assert got==old and sched==steps
            assert sum(wt(old))-sum(wt(out))==p*D0
            assert sum(max(x-y,0) for x,y in zip(wt(old),wt(out)))<=p*H
            tests += 1
            records += bool(rec)
            hits += len(rec)
            boundary += sum(x in (c+1,c+H) for x in rec.values())
    print('parameter cases',cases,'chains recovered',tests,'nonempty records',
          records,'recorded entries',hits,'boundary entries',boundary)

if __name__=='__main__':
    test()
