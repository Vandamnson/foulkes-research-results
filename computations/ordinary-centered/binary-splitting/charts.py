"""Recover ordinary Schur coefficients after a two-row multiplication."""
from strings import add, mul, positive, shift, string, highest, gaussian
from steps import counts, direct
from itertools import permutations
from functools import cache

def sub(f,g):
    return add(f,shift(g,0,-1))

def difference(a,b,L):
    t = counts(a,L,b,"direct")
    s = counts(b,L,a,"direct")
    return {(x,y):sub(t.get((b,x,y),{}),s.get((a,x,y),{}))
            for x in range(L+1) for y in range(L+1-x)}

@cache
def row(r,L):
    if r<0:
        return {}
    return {(x,y):string(r-x-y+1) for x in range(L+1) for y in range(L+1-x)
            if x+y<=r}

def times(f,g,L):
    z = {}
    for (x,y),h in f.items():
        for (v,w),m in g.items():
            if x+y+v+w<=L:
                index = x+v,y+w
                z[index] = add(z.get(index,{}),mul(h,m))
    return z

def two(A,B,L):
    p = times(row(A,L),row(B,L),L)
    q = times(row(A+1,L),row(B-1,L),L)
    return {i:sub(p[i],q.get(i,{})) for i in p}

def alt(f,x,y):
    terms = []
    # Exponent shifts in det(t_i^(4-j)) / t^rho.
    for pi in permutations(range(4)):
        k = sum(pi[i]>pi[j] for i in range(4) for j in range(i+1,4))
        terms.append(shift(f.get((x+pi[2]-2,y+pi[3]-3),{}),1-pi[1],(-1)**k))
    return add(*terms)

def check(a,b,m):
    L = a+int(b==a+1)
    N = sum(range(a,b))
    h = {0:1}
    for r in range(a,b):
        h = mul(h,string(r+1))
    multiplier = {}
    for r,w in positive(h,N).items():
        z = two(m+N-r,m+r,L)
        for pair,f in z.items():
            multiplier[pair] = add(multiplier.get(pair,{}),shift(f,0,w))
    full = times(difference(a,b,L),multiplier,L)
    f = direct(a,b,L)
    total = strict = 0
    for (x,y),v in f.items():
        if x<y or (x>m and x+y>m+2):
            continue
        degree = N+a*b-x-y
        target = positive(sub(v,f.get((x+1,y-1),{})),degree)
        w = alt(full,x,y)
        for second in range(x,(degree+2*m)//2+1):
            n = w.get(second,0)
            assert n==target.get(second-m,0)
            total += 1
            strict += n>0
    return total,strict

def examples():
    # At b=7 one group from a single marked row of size four.
    i,d = 7,4
    f = add(*(mul(string(i*(k-1)+k-d,i-k),gaussian(i-1,i-k)) for k in range(1,d+1)))
    positive(f,i*i-1-d)
    # Divide by the binary factor and extract highest weights.
    w = sub(sub(f,shift(f,1)),shift(sub(f,shift(f,1)),1))
    n = sum(w.get(r,0) for r in range(19,-1,-i))
    assert n==-1
    answer = []
    for a,b in [(6,7),(7,6)]:
        g = {(x,y):f for (j,x,y),f in counts(a,4,b,"direct").items() if j==b}
        answer.append(alt(g,4,0).get(19,0))
    assert answer==[7,7]
    actual = answer[0]-answer[1]
    print("At (19,19,4), same-row group after formal division",n,
          "target and source",answer,"ordinary difference",actual)
    # The multiplication comparison with too small a twist may differ.
    print("A mismatch outside the safe twist",end=" ")
    for a,b in [(4,5),(5,6)]:
        L = a+1
        p = times(difference(a,b,L),row(a,L),L)
        f = direct(a,b,L)
        for x in range(3,L+1):
            target = positive(f[x,0],a*b+a-x)
            w = alt(p,x,0)
            for r in range(x,(a*b+a-x)//2+1):
                if w.get(r,0)!=target.get(r,0):
                    print((a,b,x,r),w.get(r,0),target.get(r,0))
                    return
    raise AssertionError

if __name__=="__main__":
    grid = [(a,b,m) for a in range(2,6) for b in range(a+1,a+4)
            for m in sorted({0,1,a-2,a-1,a+1})]
    data = [check(*t) for t in grid]
    print("Parameter triples",len(grid),"Schur coefficients and positive cases",*map(sum,zip(*data)))
    examples()
