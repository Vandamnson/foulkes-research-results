"""Exact checks of the two assignment procedures proposed in Proof.md."""
from fractions import Fraction
from itertools import accumulate, product
from math import ceil, floor
from random import Random

rng = Random(20261231)


def prefix_gain(old, new):
    assert len(old) == len(new) and sum(old) == sum(new)
    xs = sorted(old, reverse=True)
    ys = sorted(new, reverse=True)
    sums = list(accumulate(a-b for a, b in zip(xs, ys)))
    return min(sums[:-1])


def balance():
    cases = 0
    rank_bound = Fraction(0)
    min_margin = Fraction(1)
    for m, diff, s, scale in product((3000, 7000), (2,3), (0,3,25), (1000,1501)):
        h = m+diff
        v = scale*h*h
        lo = Fraction(3*v,50*h)
        assert lo*h*50 == 3*v
        y = [v]+[rng.randrange(v+1) for _ in range(diff-1)]
        y += [rng.randrange(s+1) for _ in range(m)]
        Y = sum(y)
        lower = ceil(Fraction(Y-v,h-1) + Fraction(3*v,50*h))
        upper = (Y-1)//h
        allowed = upper-lower+1
        assert allowed*100*h >= 93*v
        # Stress test collisions with an input histogram concentrated across
        # all candidate p-values and their images p'.  The number of positions
        # assigned to one candidate is as uniform as possible.
        low_count, extra = divmod(101*v//100,allowed)
        assert 100*low_count <= 109*h
        for p in (lower, upper, (lower+upper)//2, lower+extra):
            p2 = Y-(h-1)*p
            assert p*h < Y < p2*h
            assert min(p,v-p2)>=lo
            rep = [p]*(h-1)+[p2]
            nnew = low_count + int(p-lower<extra)
            for z in (0,nnew//2,nnew):
                old = [p]*z + [p2]*(nnew-z)
                n = h+len(old)
                assert 10*n<=21*m
                surplus = prefix_gain(y+old,rep+old)
                assert 20*n*surplus >= v
                cases += 1
                rank_bound = max(rank_bound, Fraction(n,m))
                min_margin = min(min_margin, Fraction(surplus*h,v))
    print("Repeated values", cases, "largest rank ratio", rank_bound,
          "smallest surplus in units v/h", min_margin)


def distinct():
    cases = 0
    for h, floor_degree in product((3,4,7,17,45,81),(0,13)):
        v = 20000*h
        D = v//(10*h)
        for trial in range(40):
            y = [v,floor_degree]+[rng.randrange(v+1) for _ in range(h-2)]
            Y = sum(y)
            avg = Fraction(Y,h)
            excluded = set(rng.sample(range(floor(avg-D),ceil(avg+D)+1), 201))
            x = []
            partial = Fraction(0)
            for i in range(h-1):
                left = avg if partial<=0 else avg-D
                options = set(range(ceil(left),floor(left+D)+1)) - excluded - set(x)
                if i==h-2:
                    options = {u for u in options if Y-sum(x)-u not in excluded|set(x)|{u}}
                assert len(options)>=D-2-2*(len(excluded)+h)
                z = rng.choice(sorted(options))
                x.append(z)
                partial += z-avg
                assert abs(partial)<=D
            x.append(Y-sum(x))
            assert max(abs(z-avg) for z in x)<=D
            assert min(x)>=v//(2*h) and max(x)<=v-v//(2*h)
            assert prefix_gain(y,x)>=0
            assert len(set(x))==h and not (set(x)&excluded)
            cases+=1
    print("Distinct values",cases,"profiles")


def exponents():
    X = lambda num: 1 << (40*num)  # X^(num/1000) at X=2^40000
    m = 100000
    # The displayed inequalities use monotone ratios in X or m.
    assert 21*(2*m+3) <= 10*X(1)
    assert 3*m+20+2*X(1) <= X(2)
    assert 6*X(499) <= X(500)
    assert 1000*X(375) <= X(500)
    assert 1000*X(375+122) <= X(500)
    assert 2*X(375) <= X(376)
    assert 124*X(242)+4*X(372) <= 5*X(372)
    assert 62*X(242)+4*X(250) <= 5*X(250)
    # Bounds on the number of intervals, the record count and the margins.
    assert 1600*(X(242)+5*X(372)) <= X(375)
    assert 4*(X(363)+5*X(371)) <= X(375)
    assert 360000*1000 <= X(3) and 44*1000 <= X(4)
    assert 395*40 <= X(7) and 5*40 <= X(8)
    assert 1+90*5*X(121+372) <= X(1000)
    assert 1+5*X(242+250) <= X(1000)
    assert 130000*(m-7) >= (1000+121*1001+100+5000)*m
    assert 40*197*8*(m//200-40)*10 >= (2552+50)*m
    # Distinct assignments, allowing exclusions on both final coordinates.
    for v, length, u in ((499,502,501),(244,878,877)):
        assert 9<=X(1)
        assert 99*X(length) >= 1000*(X(u)+2+2*(X(v)+X(122)))
    assert (501-499)*m >= (10+25+1+100)*1000
    assert (877-244-376)*m >= (10+25+1+100)*1000
    assert 2006*40001*694 <= 1000*X(1)
    assert (1<<25)*40001*694 <= 1000*X(1)
    print("Uniform exponent and overlap checks passed")


if __name__=='__main__':
    balance()
    distinct()
    exponents()
