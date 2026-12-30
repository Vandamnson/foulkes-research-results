"""Verify the marked substitution over the integers for both site parities."""
from collections import defaultdict
from itertools import combinations
from math import factorial

assert __debug__


def check(q, s):
    u = q-1
    d = u
    h = d-s-1
    assert h > 0

    def bits(I):
        return sum(1 << i for i in I)

    def sign(x, i):
        return (-1)**(x & ((1 << i)-1)).bit_count()

    def parity(x):
        return (q+x.bit_count()) % 2

    def put(out, t, cells, coeff):
        if not coeff:
            return
        odd = [z for z in cells if parity(z)]
        if len(set(odd)) < len(odd):
            return
        inv = sum(v > w for j, v in enumerate(odd) for w in odd[j+1:])
        out[t, tuple(sorted(cells))] += coeff*(-1)**inv

    def clean(out):
        return {k: c for k, c in out.items() if c}

    def substitute(F):
        def expand(t, done, todo, c):
            if not todo:
                put(out, t, done, c)
                return
            x = todo[0]
            if x.bit_count() > s:
                expand(t, done+(x,), todo[1:], c)
                return
            available = [i for i in range(d) if not (x | t) >> i & 1]
            for r in range(min(len(available), h-t.bit_count())+1):
                for I in combinations(available, r):
                    # Right-appended tag and left exterior multiplication.
                    a = c*factorial(r)
                    y, v = x, t
                    for i in I:
                        a *= (-1)**(sum(map(parity, done))+(v >> (i+1)).bit_count())
                        a *= sign(y, i)
                        y |= 1 << i
                        v |= 1 << i
                    expand(v, done+(y,), todo[1:], a)

        out = defaultdict(int)
        for (t, cells), v in F.items():
            expand(t, (), cells, v)
        return clean(out)

    def operate(F, mode, i=None):
        out = defaultdict(int)
        for (t, cells), c in F.items():
            for k, x in enumerate(cells):
                if not x >> u & 1:
                    continue
                a = c*sign(x, u)
                y = x ^ (1 << u)
                rest = cells[:k]+cells[k+1:]
                if mode == 'contract':
                    if y.bit_count() >= s:
                        a *= (-1)**(t.bit_count()+sum(map(parity, cells[:k])))
                        put(out, t, (y,)+rest,
                            a*(-1)**(parity(y)*sum(map(parity, cells[:k]))))
                else:
                    for j in range(d) if mode == 'tag' else (i,):
                        if y >> j & 1 or mode == 'tag' and t >> j & 1:
                            continue
                        b = a*sign(y, j)
                        r = t
                        if mode == 'tag':
                            b *= sign(t, j)
                            r |= 1 << j
                        m = cells[:k]+(y | (1 << j),)+cells[k+1:]
                        put(out, r, m, b)
        return clean(out)

    n, terms = 0, 0
    for idx, K in enumerate(combinations(range(d), s-1)):
        x = bits(K+(u,))
        small = bits(range(s))
        large = bits(range(s+1))
        for cell in [(), (small,), (small, large)]:
            F = {(0, tuple(sorted((x,)+cell))): 1}
            G = substitute(F)
            assert operate(G, 'contract') == substitute(operate(F, 'tag'))
            for i in range(d):
                assert operate(G, 'replace', i) == substitute(operate(F, 'replace', i))
            n += 1
            terms += len(G)
    print(q, s, h, (q+s)%2, n, terms)


print('q s order parity monomials terms')
for q, s in [(6, 2), (7, 3), (8, 3), (8, 4), (9, 4)]:
    check(q, s)
