"""Check the discrete inputs to the shifted-site construction.

Small samples are finite calculations. They do not give an onset for
Theorem C. A scalar variant also checks the lower bound by (26).
"""
from itertools import product
from math import comb
from collections import Counter
from coefficients import partitions, coeff, table, even


def ceil_multiple(m,d):
    return ((m+d-1)//d)*d


def shifted_degrees(d, positive, neutral):
    g = 1 if d%2 else 2
    m = ceil_multiple(len(positive),d)
    sites = ([(j+g,j,d-g) for j in positive]+[(j,j,d) for j in neutral]+
             [(2+g,2,d-g)]*(m-len(positive))+[(2,2+g,d+g)]*m)
    assert sum(x-y for x,y,u in sites)==0
    assert all(x+u==y+d and y>=2 and u>=0 for x,y,u in sites)
    assert (d+g)%2==(d-g)%2==0
    assert m*(d+g)//d + m*(d-g)//d == 2*m
    return sites


def scalar_checks():
    for d, b, limit in ((1,22,14),(2,24,14)):
        g = 1 if d%2 else 2
        # Use j>=3. The artificial site (2+g,2) is then distinguishable,
        # and the compensators have smaller X degree than Y degree.
        def high(size):
            for w in partitions(size,size//3,size):
                if not w or min(w)>=3:
                    yield w
        orbits = set()
        counts = Counter()
        for size in range(limit+1):
            for e in range(size+1):
                for positive,neutral in product(high(e),high(size-e)):
                    if not positive:
                        continue
                    sites = shifted_degrees(d,positive,neutral)
                    c = sum(y for x,y,u in sites)
                    if c>limit or b<2*(d+1+len(sites))-1:
                        continue
                    reserve = b-2*ceil_multiple(len(positive),d)-even(max(d,len(neutral)))
                    if reserve<max(d,c):
                        continue
                    key = tuple(sorted(sites))
                    assert key not in orbits
                    orbits.add(key)
                    counts[c] += 1
        assert counts
        print('d b c | shifted copies target')
        for c, lower in sorted(counts.items()):
            target = coeff(d,b,limit,b,c)
            assert target>=lower
            print(d,b,c,'|',lower,target)
        table.cache_clear()


def padding():
    # J distinct almost equal parts with sum E and both dominance bounds.
    n = 0
    for d in (1,2,3,4,7,10,17):
        for r,s in [(1,1),(2,5),(5,2),(13,14),(31,33)]:
            J = 8*(d+r+s+1)
            for rem in range(J):
                E = 4*J*J+rem
                floor = E//J
                t = [floor+2*j-J-1+int(j>J-rem) for j in range(1,J+1)]
                assert len(set(t))==J and sum(t)==E
                assert min(t)>floor//2 and s*max(t)<=E
                assert (d+r)*(max(t)+d)<=E+J*d
                n+=1
        for k in (0,1,d,2*d-1,2*d,2*d+1):
            shifted_degrees(d,[6]*k,[6,6,7])
    print('padding lists verified',n)


def replacements():
    # Count the prescribed pair choices at finite parameters in (14)-(15),
    # checking inequalities purely by integer powers (e < 3).
    for B in (1,3,10,40,100):
        J = 200*B+3
        L = 10**26
        c = 40*L
        E = 3*L//2
        v, h = divmod(E,J)
        forbidden = (2*c)//v
        assert v//8 - (v+9)//10 + 1 > 3*forbidden
        for x in ((v+9)//10,v//8):
            triple = [v+x,v+x+1,v-2*x-1+h]
            assert len(set(triple))==3 and sum(triple)==3*v+h
            assert 2*min(triple)>=v and max(triple)<=2*v
        avail = v//20 - forbidden - 3
        k = (J-3)//2
        total = comb(avail,k)
        assert total**3 * (100*J**2)**J >= E**J
        assert total * L**J > (c+1)**B*(12*c)**J
        print('B',B,'replacement choices at least 2^%d'%(total.bit_length()-1))


if __name__ == '__main__':
    assert __debug__
    scalar_checks()
    padding()
    replacements()
