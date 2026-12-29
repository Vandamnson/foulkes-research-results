"""Enumerate squarefree choices in small active groups, without using induction."""
from collections import Counter
from itertools import product
from math import prod

U, H, Z, OUT = 'u', 'h', 'z', 'out'


def coefficients(rows, w, marked=frozenset(), history=()):
    if not rows:
        yield history
        return
    row = rows[0]
    for pos in ((w,) if w in row else row):
        if pos not in marked:
            yield from coefficients(rows[1:], w, marked | ({pos} if pos != w else set()),
                                    history + (pos,))


def degree(rows):
    return Counter(v for row in rows for v in row)


def support_minus_order(rows):
    return len(degree(rows)) - len(rows)


def det(values):
    if len(values) == 1:
        return values[0][0]
    return sum((-1)**i * v[0] * det([u[1:] for j, u in enumerate(values) if j != i])
               for i, v in enumerate(values))


def example(r, s, j, parity, attach, change, totals):
    """Keep four residual factors, cycling nonsingleton positions."""
    delta = int(j > s)
    ell = 3 + s + delta - j
    donors = ['d'+str(i) for i in range(ell)]
    anchors = ['a'+str(i % attach) for i in range(j)]
    bridges = ['c'+str(i) for i in range(s)]
    centers = ['v'+str(i) for i in range(4)]
    core = []
    for i in range(4):
        f = [centers[(i+t) % 4] for t in range(r+1)]
        if i < s:
            f[-1] = bridges[i]
        core.append(f)
    pairs = [[U, donors[0]], [U, donors[1]]]
    pairs.extend([[U, H], [H, donors[2]]] if parity else [[U, donors[2]]])
    pairs.extend([c, t] for c, t in zip(bridges, anchors[:s] + donors[3:], strict=True))
    if delta:
        pairs.append([Z, anchors[-1]])
    special = [pair + [centers[(i*change+t) % 4] for t in range(r-1)]
               for i, pair in enumerate(pairs)]
    rows = special + core
    b0 = len(special)
    k = len(rows)
    raw = degree(rows)
    assert raw[U] == 3 and all(raw[c] == 2 for c in bridges)
    assert len(raw) == k+s+1+delta+len(set(anchors))-j
    wanted = set(centers + bridges + [H]*parity + [Z]*delta)
    assert len(wanted) == k-3
    wanted_hits = 0
    for w in [OUT] + list(raw):
        for selected in coefficients(rows, w):
            used = set(selected) - {w}
            assert len(used) == k - raw[w]
            if w == U and set(anchors) & used:
                continue  # marks required in the private groups
            old = [[x for x in row if x != y] for row, y in zip(rows, selected)]
            assert all(len(row) == r for row in old)
            if w in centers:
                residual = old[b0:]
                assert support_minus_order(residual) <= s-1
                if s == 1 and support_minus_order(residual) == 0:
                    assert degree(residual)[bridges[0]] == 1
                    totals['even with singleton'] += 1
                totals['center'] += 1
            elif w != U or set(donors) & used:
                fresh = [row for row in old if not set(anchors).intersection(row)]
                assert len(fresh) >= k-j
                assert support_minus_order(fresh) <= s-1
                totals['other' if w != U else 'marked donor'] += 1
            elif set(bridges).intersection(selected[b0:]):
                assert support_minus_order(old[b0:]) <= s-1
                totals['bridge in residual'] += 1
            else:
                assert used == wanted and set(selected[b0:]) == set(centers)
                assert list(selected[:b0]) == [row[0] for row in special]
                assert old[:b0] == [row[1:] for row in special]
                assert support_minus_order(old) == s+len(set(anchors))-j
                wanted_hits += 1
    # Evaluate the signed expansion at integer points to record which
    # small residual examples also have a nonzero desired coefficient.
    coords = {v: [t**z for z in range(r)]
              for t, v in enumerate(centers+bridges, 1)}
    value = 0
    matchings = 0
    for selected in coefficients(core, OUT):
        if set(selected) != set(centers):
            continue
        matchings += 1
        value += prod((-1)**row.index(y) * det([coords[x] for x in row if x != y])
                      for row, y in zip(core, selected))
    assert wanted_hits == matchings and matchings > 0
    totals['desired expansion terms'] += wanted_hits
    totals['groups'] += 1
    totals['nonzero evaluated residual coefficient'] += bool(value)


if __name__ == '__main__':
    for r in (2, 3):
        totals = Counter()
        for s in range(4):
            for j in range(s+2):
                for parity, attach, change in product((0, 1), range(1, max(j, 1)+1), (1, 3)):
                    example(r, s, j, parity, attach, change, totals)
        print('rank', r)
        for key, n in sorted(totals.items()):
            print(' ', key, n)
