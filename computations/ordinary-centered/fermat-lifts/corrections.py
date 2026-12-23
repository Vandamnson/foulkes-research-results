"""Check (15) and the simultaneous extension by symbolic site polynomials."""
from collections import Counter
from itertools import product,permutations
from math import prod


def bracket(pos, neg=()):
    return (tuple(sorted(pos)),tuple(sorted(neg)))


def multiply(a,b):
    z = Counter()
    for m,x in a.items():
        for n,y in b.items():
            z[tuple(sorted(m+n))] += x*y
    return Counter({a:b for a,b in z.items() if b})


def add(z,p,s):
    for m,x in p.items():
        z[m] += s*x


def power(direction,count,extra=(),neg=()):
    p = Counter()
    for word in product(direction,repeat=count):
        p[(bracket(word+extra,neg),)] += 1
    return p


def lift(j,letters,directions):
    # Clear denominators by (j+1)R(z)^2 per X. For ANY positive
    # position y, L or E has numerator (j+1)[z^j y X]R-j[z^(j-1)y][z^(j+1)X].
    if not directions:
        return Counter({(bracket(letters),):1})
    def rec(i,remaining,unmatched):
        if i==len(directions):
            return Counter({(bracket(remaining,unmatched),):1})
        z = directions[i]
        R = power(z,j)
        result = Counter()
        f = rec(i+1,remaining,unmatched+(i,))
        add(result,multiply(f,multiply(R,R)),j+1)
        for index,y in enumerate(remaining):
            g = rec(i+1,remaining[:index]+remaining[index+1:],unmatched)
            a = multiply(power(z,j,(y,),(i,)),R)
            b = multiply(power(z,j-1,(y,)),power(z,j+1,(),(i,)))
            add(result,multiply(g,a),-j-1)
            add(result,multiply(g,b),j)
        return Counter({m:x for m,x in result.items() if x})
    return rec(0,letters,())


def deriv(p,a,b,raising=False):
    out = Counter()
    for word,x in p.items():
        for l,(pos,neg) in enumerate(word):
            m = pos.count(a)
            if not m:
                continue
            old,sub = list(pos),list(neg)
            old.remove(a)
            if raising:
                old.append(b)
            else:
                m *= neg.count(b)
                if not m:
                    continue
                sub.remove(b)
            key = tuple(sorted(word[:l]+word[l+1:]+(bracket(old,sub),)))
            out[key] += m*x
    return Counter({k:v for k,v in out.items() if v})


def signed(S):
    for p in permutations(S):
        yield p,(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])


def extend(j,h,p):
    # j local determinants with one formal Z in each of h columns.
    # Test the shear and contraction equations separately from the
    # support argument, which requires larger dimension.
    core = tuple(range(j))
    choices = [list(signed(core+(j+i,) if i<h else core)) for i in range(j)]
    result = Counter()
    for terms in product(*choices):
        columns = [z for z,s in terms]
        sign = prod(s for z,s in terms)
        y = {j+i:columns[i][-1] for i in range(h)}
        ground = tuple(bracket(tuple(col[r] for col in columns)) for r in range(j))
        for word,x in p.items():
            raw = tuple(bracket(tuple(y.get(a,a) for a in pos),neg) for pos,neg in word)
            result[tuple(sorted(ground+raw))] += sign*x
    return Counter({k:v for k,v in result.items() if v})


def run(j,h,directions,with_shear):
    t = len(directions)
    core = tuple(i%j for i in range(j+t-h))
    letters = core+tuple(range(j,j+h))
    p = lift(j,letters,directions)
    assert p
    for a,b in product(range(j+h),range(t)):
        assert not deriv(p,a,b)
    q = 0
    if with_shear:
        lifted = extend(j,h,p)
        q = len(lifted)
        if j%2:
            # Swapping two entire vertices in this isolated block changes
            # every column sign, even when some columns are extended.
            assert q == 0
            print(j,h,t,len(p),'isolated odd block cancels')
            return
        assert q
        for a,b in product(range(j+h),range(t)):
            assert not deriv(lifted,a,b)
        for a,b in product(range(j,j+h),range(j)):
            assert not deriv(lifted,a,b,True)
    print(j,h,t,len(p),q)


if __name__ == "__main__":
    print("j u l terms after contraction lift, terms after shear lift (0 if omitted)")
    run(2,2,[(0,1),(1,)],True)
    run(2,1,[(0,1)],True)
    run(2,2,[(0,)],True)
    run(3,2,[(0,)],True)
    run(3,2,[(0,1),(1,2)],False)
    run(4,1,[(0,2),(2,3)],False)
    run(5,3,[(0,),(1,),(1,2)],False)
