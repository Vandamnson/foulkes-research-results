"""Checks for the truncated binary character formula and low-site packing."""
from collections import Counter
from itertools import permutations


def sign(word):
    return (-1)**sum(i > j for u, i in enumerate(word) for j in word[u+1:])


def full(cap, E, U):
    # Character with one X letter and two Y letters. The pure Y quadratic
    # algebra is restored exactly at the last extraction.
    a = {(0, 0, 0, 0): 1}
    for d in range(2, cap+1):
        for x in range(d+1):
            if x == 0 and d == 2:
                continue
            for y in range(d-x+1):
                new = Counter()
                for (t, i, j, k), n in a.items():
                    while t <= E and i <= U:
                        new[t, i, j, k] += n
                        t += d-2
                        i += x
                        j += y
                        k += d-x-y
                a = new
    for letter in range(1, 4):
        new = Counter(a)
        for wt, n in a.items():
            r = list(wt)
            r[0] += 1
            r[letter] += 1
            if r[0] <= E and r[1] <= U:
                new[tuple(r)] -= n
        a = new
    return a


def pure(x, y):
    # Solutions to 2i+j=x and 2k+j=y, with nonnegative i,j,k.
    if min(x, y) < 0 or (x+y) % 2:
        return 0
    return min(x, y)//2+1


def schur(data, q, t, D, U):
    s = 0
    for perm in permutations(range(3)):
        x, y, z = q+perm[0], q-t+perm[1]-1, U+perm[2]-2
        s += sign(perm)*sum(n*pure(x-j, y-k)
                            for (e, i, j, k), n in data.items() if e == D and i == z)
    return s


def generators(cap):
    # (cost, number of X letters, harmonic order on the two Y letters).
    yield 0, 2, 0
    for i in range(4):
        yield 1, i, 3-i
    for d in range(4, cap+1):
        for i in range(d+1):
            for order in range(d-i, -1, -2):
                yield d-2, i, order


def binary(cap, E, U, reflection):
    a = {(0, 0, 0): 1}
    for cost, i, w in generators(cap):
        if w and reflection:
            # Under reflection the two variables must occur equally often.
            weights = (0,)
            cost, i = 2*cost, 2*i
        else:
            weights = (w, -w) if w else (0,)
        for h in weights:
            new = Counter()
            for (e, x, y), n in a.items():
                while e <= E and x <= U:
                    new[e, x, y] += n
                    e += cost
                    x += i
                    y += h
            a = new
    return a

def extraction():
    E = U = 6
    q = 32
    total = positive = 0
    for cap in range(3, 9):
        src = full(cap, E, U)
        tor = binary(cap, E, U, False)
        ref = binary(cap, E, U, True)
        for D in range(E+1):
            for u in range(U+1):
                for t in range(9):
                    if (u-t-D) % 2:
                        continue
                    assert t+3*D+u <= q
                    f = schur(src, q, t, D, u)
                    rot = sum(tor[D, u, w] for w in range(-t, t+1, 2))
                    swap = ref[D, u, 0] if t % 2 == 0 else 0
                    assert 2*f == rot+swap and f >= 0, (cap, D, u, t, f, rot, swap)
                    total += 1
                    positive += int(f > 0)
    print('Weyl and orthogonal extractions', total, 'positive', positive)


def assignment(cap, gap):
    used = set()
    allowed = set(generators(cap))
    extra = {(2, 0, 4), (3, 0, 3), (4, 0, 2)}
    special = {(1, 0): (1, 3), (1, 1): (1, 2),
               (2, 0): (2, 0), (2, 1): (2, 1),
               (3, 0): (2, 2), (3, 1): (2, 3)}
    assert extra <= allowed
    for cost in range(1, cap+(gap == 2)):
        for x in range(cost+2) if gap == 1 else [cost]:
            if gap == 1:
                wt, h = special.get((cost, x), (cost-1, (cost+1-x) % 2))
            else:
                wt, h = (1, 2) if x == 1 else (x-2, 0)
            gen = (wt, x, h)
            assert 0 <= wt <= cost and (wt-x-h) % 2 == 0 and h <= 3
            assert gen in allowed and gen not in extra and gen not in used
            used.add(gen)
    return len(used)


def fill():
    total = 0
    for R in range(74, 3001):
        for w in range(-3, 4):
            if (w-R) % 2:
                continue
            correction = {0: (0, 0), 1: (-3, 2), 2: (0, -2), 3: (-3, 0)}
            x, y = correction[abs(w)]
            if w < 0:
                x, y = -x, -y
            assert x+y == -w
            rem = R-abs(x)-2*abs(y)
            assert rem > 64 and not rem % 2
            copies = set()
            for v in range(8):
                if (rem-6*v) % 4:
                    continue
                u = (rem-6*v)//4
                assert u >= 0 and 4*u+6*v == rem
                copies.add((2*u, 2*v+int(x != 0), int(y != 0)))
            assert len(copies) >= 4
            total += 1
    print('spare excess and reflection cases', total)


if __name__ == '__main__':
    assert __debug__
    extraction()
    print('assigned generators', sum(assignment(c, g)
              for c in list(range(6, 65))+[127, 256] for g in (1, 2)))
    fill()
