"""Direct orbit enumeration and the discrete expansion, with two transverse letters."""
from collections import Counter
from functools import cache
from strings import shift, mul, string, add, gaussian, positive

@cache
def counts(j,L,N,mode):
    # In 'marked' each positive transverse site has only one copy.
    # 'direct' enumerates complete site monomials including the pure binary ones.
    z = {(0,0,0): {0:1}}
    for r in range(0 if mode=="direct" else 1,min(j,L)+1):
        for x in range(r+1):
            for w in range(1 if mode=="marked" else j-r+1):
                for s in range(N):
                    for u in range(L-r+1):
                        for v in range(L-r-u+1):
                            if (s,u,v) not in z:
                                continue
                            key = s+1,u+x,v+r-x
                            z[key] = add(z.get(key,{}),shift(z[s,u,v],w))
    return z

def product(a,b):
    return mul(*(string(v) for v in range(a,b+1)))

def expansion(a,b,j,L):
    out = {}
    body = counts(j,L,L,"body")
    extra = counts(j+1,L,L,"marked")
    for (m,x,y),h in body.items():
        for (k,v,w),z in extra.items():
            p = x+y+v+w
            if k==0 or p>L:
                continue
            l = m+k
            r = mul(gaussian(a,b-l),*(string(t-l) for t in range(a+1,j+1)),
                    product(j+2,b))
            i = j+1
            f = mul(h,r,string(i*(k-1)+k-v-w,i-k))
            assert z.keys()=={0}
            key = x+v,y+w
            out[key] = add(out.get(key,{}),shift(f,0,z[0]))
    return out

def direct(a,b,L):
    f = counts(a,L,b,"direct")
    h = counts(b,L,a,"direct")
    t = product(a+1,b)
    return {(x,y):mul(t,add(f.get((b,x,y),{}),shift(h.get((a,x,y),{}),0,-1)))
            for x in range(L+1) for y in range(L+1-x)}

def check(a,b):
    L = a+int(b==a+1)
    total = direct(a,b,L)
    diff = dict(total)
    n = a*b+sum(range(a,b))
    nonzero = 0
    stepcount = 0
    for j in range(a,b):
        h = expansion(a,b,j,L)
        for pair in total:
            diff[pair] = add(diff[pair],shift(h.get(pair,{}),0,-1))
        for x,y in total:
            if x<y:
                continue
            f = add(h.get((x,y),{}),shift(h.get((x+1,y-1),{}),0,-1))
            v = positive(f,n-x-y)
            nonzero += bool(v)
            stepcount += 1
    assert not any(diff.values())
    for x,y in total:
        if x<y:
            continue
        f = add(total[x,y],shift(total.get((x+1,y-1),{}),0,-1))
        positive(f,n-x-y)
        if x+y<=a:
            assert bool(f)==(x>=2)
    return len(total),stepcount,nonzero

if __name__=="__main__":
    grid = [(a,b) for a in range(1,7) for b in range(a+1,a+5)]
    output = [check(a,b) for a,b in grid]
    print("Pairs",len(grid),"range of a 1 to 6, gaps 1 to 4")
    print("All-weight polynomial identities, step characters, nonzero",*map(sum,zip(*output)))
    for a,b in [(3,4),(4,7),(6,7),(6,10)]:
        print("Example",a,b,output[grid.index((a,b))])
