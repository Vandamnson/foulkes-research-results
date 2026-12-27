"""Expand formal moments using partitions of the sites, then specialize.
Compare with the exact finite operator of the preceding paper.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import factorial as fac, perm, prod
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'fixed-order'))
from direct import compact, evaluate, null
from ranks import columns, partitions, probes

assert __debug__

# A site value is a tuple of X indices, a b-degree and a w-degree.
empty = ((), 0, 0)
bvar = ((), 1, 0)
wvar = ((), 0, 1)


def combine(x, y):
    return (tuple(sorted(x[0]+y[0])), x[1]+y[1], x[2]+y[2])


def singleton(letter):
    return ((letter,), 0, 0)


def first(mon):
    return len(mon[0]) == mon[2] == 1 and not mon[1]


def allowed(mon):
    return not (len(mon[0]) == 1 and mon[1] <= 1 and mon[2] == 0)


def groups(receiver, marked, other, free):
    # Inclusion-exclusion only against i on the unmarked higher moments.
    for bits in product((0, 1), repeat=len(other)):
        c = (-1)**sum(bits)
        r = receiver
        ps = list(free)
        for bit, expr in zip(bits, other):
            if bit:
                r = combine(r, expr)
            else:
                ps.append(expr)
        if not all(map(allowed, ps)):
            continue
        # Enforce pairwise distinctness by the partition lattice Mobius function.
        nodes = [r]+marked
        for part in partitions(len(nodes)):
            acc = ps[:]
            mult = c
            blank = False
            for block, _, size in part:
                y = empty
                for j in block:
                    y = combine(y, nodes[j])
                if not allowed(y):
                    break
                mult *= (-1)**(size-1)*fac(size-1)
                if y == empty:
                    assert 0 in block
                    blank = True
                else:
                    acc.append(y)
            else:
                yield tuple(sorted(acc)), mult, blank


def choices(col, t):
    # Expand in the scalar Taylor increment. Tags are
    # 0 local T term, 1 receiver, 2 separate marked label, 3 Taylor increment.
    single = [x[0] for x, _, w in col if len(x) == w == 1]
    higher = [(x, len(b), w) for x, b, w in col if len(x) > 1]
    assert len(higher)+len(single) == len(col)
    factors = [(-1, wvar)]*t
    for j, (_, b, w) in enumerate(higher):
        factors.extend([(j, bvar)]*b+[(j, wvar)]*w)
    for tags in product(*(range(4 if v == wvar else 3) for _, v in factors)):
        e = sum(tg != 0 for tg in tags)
        sign, shift, i0 = 1, 0, empty
        extra = []
        low = [empty]*len(higher)
        if tags.count(3) > 2:
            continue
        for tg, (j, v) in zip(tags, factors):
            if not tg:
                if j < 0:
                    shift += 1
                else:
                    low[j] = combine(low[j], v)
            elif tg == 2:
                sign *= -1 if j < 0 else 1
                extra.append(v)
            else:
                sign *= 1 if j < 0 else -1
                if tg == 1:
                    i0 = combine(i0, v)
        for der in product((0, 1), repeat=len(single)):
            order = sum(der)+tags.count(3)
            if order not in (1, 2):
                continue
            free = []
            i1 = i0
            for idx, take in zip(single, der):
                if take:
                    i1 = combine(i1, singleton(idx))
                else:
                    free.append(((idx,), 0, 1))
            for transfers in product(*(range(-1, len(x)) for x, _, _ in higher)):
                rec, marked, other = i1, extra[:], []
                for tr, (x, _, _), y in zip(transfers, higher, low):
                    if tr < 0:
                        other.append(combine((x, 0, 0), y))
                    else:
                        rec = combine(rec, singleton(x[tr]))
                        marked.append(combine((x[:tr]+x[tr+1:], 0, 0), y))
                q = len(marked)
                if e > q+2:
                    continue
                opts = [(rec, shift)] if order == 1 else [(rec, shift+1), (combine(rec, wvar), shift)]
                for recv, power in opts:
                    for word, factor, blank in groups(recv, marked, other, free):
                        yield e, q, power, word, blank, order, sign*factor


def expand(terms, r, a):
    exact = defaultdict(Q)
    limit = defaultdict(Q)
    for (e, q, power, word, blank, order), mult in terms.items():
        base = Q(mult*2*(-1)**q, fac(2+q-e))
        coef = base*Q(a-1 if blank else 1, perm(a, e))
        if order == 2:
            coef *= -Q(a-r+2, a-r+1)
            base *= -1
        exact[power, word] += coef
        if e == int(blank):
            limit[power, word] += base
        assert e >= int(blank)
    return exact, limit


def read(poly, rows, shift):
    def val(mon):
        x, b, w = mon
        return sum(prod(X[j] for j in x)*(B[0]**b if b else 1)*h**w for X, B, h in rows)
    return sum(c*shift**k*prod(map(val, word)) for (k, word), c in poly.items() if c)


def weight(power, word, t, L):
    w = [len(x)-b-h for x, b, h in word]
    pure = sum(len(x) == 2 and b+h == 0 for x, b, h in word)
    n = len(word)
    if t:
        return (power == t-1 and not any(w))*L**n
    nz = sorted(v for v in w if v)
    if power == 1 and pure and nz == [2]:
        return L**(n+1)
    if power or any(map(first, word)):
        return 0
    if pure and nz == [-1, 2]:
        return L**n
    if nz == [1] and any(len(x) >= 2 and len(x)-b-h == 1 for x, b, h in word):
        return L**n
    return 0


def numeric(rows, shift, t, col, r, a):
    data = rows+[null(rows)]
    out = Q(0)
    for i, (_, _, h) in enumerate(data):
        _, g, h2 = evaluate(compact(data, shift, i, t, col), a)
        out += (1 if i < len(rows) else a-1-len(rows))*(
            g-(shift+h)*Q(a-r+2, a-r+1)*h2)
    return out


def recover(leading, L):
    # Recover H_{>=2} from C_2, and H_1 from C_1. This portion of
    # the inverse needs no subtraction. C_0 is tested after restricting
    # the input to H_0, just as after subtracting the other two parts.
    high, linear, zero = defaultdict(Q), defaultdict(Q), defaultdict(Q)
    for (power, word), v in leading.items():
        if not v or not weight(power, word, 0, L):
            continue
        rest = list(word)
        if power:
            xx = next(x for x in rest if len(x[0]) == 2 and x[1]+x[2] == 0)
            rest.remove(xx)
            full = tuple(sorted(rest+[((j,), 0, 1) for j in xx[0]]))
            s = sum(map(first, full))
            high[full] -= Q(2*v, s*(s-1))
        elif any(len(x)-b-h == -1 for x, b, h in word):
            xx = next(x for x in rest if len(x[0]) == 2 and x[1]+x[2] == 0)
            donor = next(x for x in rest if len(x[0])-x[1]-x[2] == -1)
            rest.remove(xx)
            rest.remove(donor)
            all_x = xx[0]+donor[0]
            k = len(donor[0])+1
            for i, letter in enumerate(all_x):
                # Differentiate in W, then subtract 1/k times the total derivative.
                factor = Q(int(i < 2)*k-1, k*(k-1))
                x = tuple(sorted(all_x[:i]+all_x[i+1:]))
                full = tuple(sorted(rest+[((letter,), 0, 1), (x, donor[1], donor[2])]))
                linear[full] -= Q(3*v*factor, len(full)-1)
        else:
            mark = next(x for x in rest if len(x[0])-x[1]-x[2] == 1)
            rest.remove(mark)
            full = tuple(sorted(rest+[combine(mark, wvar)]))
            zero[full] -= Q(v, 2*sum(x[2] for x in full))
    return [{k: v for k, v in ans.items() if v} for ans in (high, linear, zero)]


def recover_check(records, L):
    # A signed combination of every column of the t=0 block.
    combined, projected = defaultdict(Q), defaultdict(Q)
    wanted = [{}, {}, {}]
    for count, (col, leading) in enumerate(records, 1):
        scale = (-1)**count*(count+1)
        key = tuple(sorted((x, len(b), h) for x, b, h in col))
        group = 2-min(2, sum(map(first, key)))
        wanted[group][key] = scale
        for j, v in leading.items():
            combined[j] += scale*v
            if group == 2:
                projected[j] += scale*v
    assert recover(combined, L)[:2] == wanted[:2]
    assert recover(projected, L)[2] == wanted[2]
    print('recovered pieces', [len(part) for part in wanted])


if __name__ == '__main__':
    rng = Random(1746)
    for r, p in [(3, 0), (3, 1), (5, 0)]:
        n = r+p
        a = 13
        L = 2*n
        tested = terms = 0
        records = []
        lower, upper = Q(10**6), Q(0)
        for t in range(r+1):
            for col in columns(r-t, p):
                # Two shapes of evaluation data, including a free common shift.
                table = defaultdict(int)
                for *key, mult in choices(col, t):
                    table[tuple(key)] += mult
                exact, limit = expand(table, r, a)
                if not t:
                    records.append((col, limit))
                for size in (5, 6):
                    rows, shift = probes(rng, size, r-t, p)
                    value = numeric(rows, shift, t, col, r, a)
                    assert read(exact, rows, shift) == value, (t, col, rows)
                # Single-column checks of sizes, not a proof for linear combinations.
                bound = 2**17*n**4+1
                finite, leading = expand(table, r, bound)
                assert leading == limit
                lo = sum(abs(v)*weight(*key, t, L) for key, v in leading.items())
                hi = sum(abs(v-leading.get(key, 0))*weight(*key, t, L)
                         for key, v in finite.items())
                lower = min(lower, Q(lo, L**len(col)))
                upper = max(upper, Q(hi, L**len(col)))
                tested += 1
                terms += sum(v != 0 for v in exact.values())
        recover_check(records, L)
        assert lower >= Q(1, 30)
        assert upper <= Q(4096*n**4, bound)
        print('r', r, 'p', p, 'columns', tested, 'nonzero terms', terms)
        print('min leading ratio', lower, 'max error ratio', upper)
