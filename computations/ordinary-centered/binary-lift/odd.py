"""Independent first-column extraction using one odd and one ordinary letter.

Use the Schur creation formula s_nu = sum (-1)^l e_(h+l) h_l^perp s_(e)
for tau=(e). Perform both crossing corrections in the original orientation.
Coefficients are arbitrary-size integers in centered steps of two.
"""
from collections import Counter
from itertools import combinations_with_replacement


def ratio(p,top,bottom):
    # Exact division by products (1-q^j). Keep all signed coefficients.
    for u in top:
        q = p+[0]*u
        for i,x in enumerate(p):
            q[i+u] -= x
        p = q
    for v in bottom:
        q = p[:]
        for i in range(v,len(q)):
            q[i] += q[i-v]
        assert not any(q[-v:])
        p = q[:-v]
    return p


def add(p,q,sign):
    if not q:
        return p
    if not p:
        return [sign*k for k in q]
    assert (len(p)-len(q))%2==0
    n = (len(p)-len(q))//2
    if n<0:
        p = [0]*(-n)+p+[0]*(-n)
        n = 0
    for j,c in enumerate(q):
        p[j+n] += sign*c
    return p


def odd_base(d,f,lo,hi):
    # Wedge^j U_(f-1) times Sym^(d-j) U_f, then divide the
    # series by 1 + U_1 x + x^2 at zero.
    size = min(d,f)
    c = ratio([1],range(max(d,f)+1,d+f+1),range(1,size+1))
    before = last = []
    result = {}
    for j in range(hi+1):
        new = c[:]
        if last:
            new = add(new,last+[0],-1)
            new = add(new,[0]+last,-1)
        new = add(new,before,-1)
        if j>=lo:
            result[j] = new
        before,last = last,new
        if j<min(f,d):
            c = ratio(c,[f-j,d-j],[1+j,d+f-j])
        else:
            c = []
    return result


def colored(e):
    # Nonempty factors, indexed by positive ordinary degree and odd bit.
    if not e:
        yield ()
    for count in range(1,e+1):
        for parts in combinations_with_replacement(range(1,e+1),count):
            if sum(parts)!=e:
                continue
            levels = list(Counter(parts).items())
            def split(i):
                if i==len(levels):
                    yield ()
                    return
                k,m = levels[i]
                for j in range(m+1):
                    for rest in split(i+1):
                        yield ((k,j,m-j),)+rest
            yield from split(0)


def check(n,f,h,e):
    result = []
    for c in range(e+1):
        pairs = odd_base(n-c,f,h-e,h+e)
        for l in range(e+1):
            for s in range(min(2,e-l)+1):
                for pattern in colored(e-l-s):
                    if sum(j+k for i,j,k in pattern)!=c:
                        continue
                    j = sum(j for i,j,k in pattern)
                    base = pairs[h+l-j]
                    top = []
                    bot = []
                    if s==1:
                        top.append(2)
                        bot.append(1)
                    for i,x,y in pattern:
                        # x odd factors, y ordinary factors, each at degree i.
                        top.extend(range(f-i-x+1,f-i+1))
                        top.extend(range(f-i+1,f-i+y+1))
                        bot.extend(range(1,x+1))
                        bot.extend(range(1,y+1))
                    if min(top,default=1)<=0:
                        continue
                    result = add(result,ratio(base,top,bot),(-1)**(s+l))
    assert result==result[::-1]
    N = n*f-h-e
    assert (len(result)-1-N)%2==0
    diff = {}
    for m in range(e+1,N//2+1):
        i = (len(result)-1-N)//2+m
        diff[m] = (result[i] if i>=0 else 0)-(result[i-1] if i>0 else 0)
    return diff


if __name__=="__main__":
    # The reference is computed independently by the determinant twist.
    from column import binary
    for a,h,e in [(10,8,6),(20,18,6),(100,98,6)]:
        for n,f in [(a,2*a),(2*a,a)]:
            alt = check(n,f,h,e)
            ref = binary(n,f,h,e)
            assert alt==ref
            print("Odd and mixed formulas agree at n f h e",n,f,h,e,
                  "all",len(alt),"dominant shapes, nonzero",sum(v>0 for v in alt.values()))
