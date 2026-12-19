"""Check the two-mark replacement, using integer power sums."""
from collections import Counter
from math import factorial, prod
from layers import distinct, leading, small, initial, lists, reduce_row


def full(t):
    return distinct(((0,1),)*2+((1,0),)*t,t+2)


def two_marks(t):
    u = Counter()
    for i,sign in enumerate((1,-2,1)):
        args = tuple(sorted([(2-i,i)]+[(1,0)]*(t-2+i)+[(0,1)]*(2-i)))
        for word,c in distinct(args,t+2).items():
            u[word] += sign*c
    return {w:x for w,x in u.items() if x}


def raise_y(poly):
    out = Counter()
    for word,c in poly.items():
        for j,(p,q) in enumerate(word):
            if q:
                new = tuple(sorted(word[:j]+((p+1,q-1),)+word[j+1:]))
                out[new] += c*q
    return {w:x for w,x in out.items() if x}


def quadratic(t,f):
    # Actual three-site evaluation with all other sites zero.
    sites = [(1,0),(1,1),(-2,-1)]
    def power(x,y):
        return sum(s**x*r**y for s,r in sites)
    lhs = sum(c*prod(power(*u) for u in w) for w,c in f.items() if len(w)==2)
    j = t-2
    rhs = (-1)**(t-1)*t*factorial(t-2)*3*((3*j+5+4*(-2)**j)//9)
    assert lhs == rhs != 0
    return lhs


def root_test(a,f):
    # Polarize the y letters. Sum over all a-th roots of unity by the
    # exact power-sum rule, taking the coefficient of u*v in the result.
    out = 0
    for word,x in f.items():
        for mark,(r,s) in enumerate(word):
            if not s:
                continue
            freqs = [i+2*j for i,j in word]
            freqs[mark] += (a-1)-2
            if all(k%a==0 for k in freqs):
                out += x*s*a**len(word)
    return out


def check_replacement(a,b,k):
    r = b+2-(k-1)*a
    t = b if k==2 else a+max(0,r-2)
    sizes = [a]*(k-2)
    if r==1:
        sizes[-1] -= 1
    assert a<=t<=2*a-2 and sum(sizes)+t==b
    g = {tuple(sorted(w+tuple((i,0) for i in sizes))):c
         for w,c in two_marks(t).items() if len(w)==2 and small(w,a)}
    assert g and not raise_y(g)
    if (a,b) in [(3,5),(3,8),(4,7),(5,9)]:
        rows = (distinct(w,b) for w in lists((b,2)) if len(w)>a and small(w,b))
        U = initial(rows)
        assert not reduce_row(g,U)[1]
        assert reduce_row(leading({w:c for w,c in two_marks(b).items() if small(w,a)}),U)[1]


if __name__=='__main__':
    print('b quadratic-evaluation')
    pairs = 0
    for b in range(4,15):
        f = two_marks(b)
        assert not raise_y(f) and min(map(len,f))==2
        m = full(b)
        for w,c in m.items():
            if max(t[1] for t in w)==1:
                assert f[w]*(b-1)==c
        print(b,quadratic(b,f))
        for a in range(3,b):
            k = (b+1)//a+1
            z = leading({w:c for w,c in f.items() if small(w,a)})
            assert min(map(len,z))==k
            check_replacement(a,b,k)
            pairs += 1
    print('replacement checks',pairs)
    print('a b order polarized-root-test')
    for a,m in [(3,2),(3,3),(4,2),(5,2),(4,3),(6,2),(3,5),(5,3)]:
        b = m*a-1
        f = two_marks(b)
        z = leading({w:c for w,c in f.items() if small(w,a)})
        value = root_test(a,z)
        assert value != 0 and root_test(a,{w:c for w,c in f.items() if len(w)>m+1})==0
        print(a,b,m+1,value)
