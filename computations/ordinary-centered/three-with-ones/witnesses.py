"""Finite portion of the central-concavity proof, with exact row division."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'hook-recurrence'))
from neighbor import G, corner, genuine, times
from expansions import table, evaluate, row_data


def choose(x, k, d):
    if d <= 2:
        return d+8
    if d % 2:
        if k % 2:
            return 1
        if d >= x+k-1:
            return 4 + x % 2
        if k == 2:
            return 5
        return 1
    if x % 2:
        return 2 + k % 2
    if k % 2 and k < d:
        return 8
    if k % 2 == 0 and d >= x+k-1:
        return 6
    return 7


def rows(t, x, k, d):
    a = x+k
    specials = {
        "C-": ((a-1, a+d-1, k-1),),
        "C": ((a-1, a+d-1, k),),
        "W": ((x, x+d, 1), (2*x+d-1, k-1)),
    }
    for j, row in enumerate(table(t), 1):
        if isinstance(row[0], str):
            label, *strings = row
            v = tuple(evaluate(z, x, k, d) for z in strings)
            gs = specials[label]
        else:
            p, q, v = row_data(row, x, k, d)
            gs = (p, q)
        yield j, gs, v


def divide(z):
    if not z:
        return ()
    out = []
    for i in z:
        out.append(i - (out[-1] if out else 0))
    assert out.pop() == 0
    return tuple(out)


def numerator(gs, v):
    f = (1,)
    for g in gs:
        f = times(f, G(*g) if len(g) == 2 else corner(*g))
    for r in v:
        f = times(f, (1 if r >= 0 else -1,) * abs(r))
    return f


def simple(gs, v):
    assert min(v) >= 0
    if 0 in v or 2 in v:
        return True
    even = [r for r in v if r % 2 == 0]
    if len(even) + sum(g[0]*g[1] % 2 for g in gs if len(g) == 2) >= 2:
        return True
    return len(v) == 2 and bool(even) and 2*even[0] <= sum(v)+1


def lemma(g, j):
    if len(g) != 2:
        return False
    n, p = sorted(g)
    if not (n >= 5 and n*p % 2 == 0 and 2*j+4 <= n+p):
        return False
    if n >= 9 or p >= 25:
        return True
    z = G(n, p)
    for t in range(0, j+1, 2):
        l = (n*p-t)//2
        if 2*z[l-1] < z[l] + z[l-2]:
            return False
    return True


def printed():
    # Each triple is a base plus even multiples of the listed directions.
    X, K, D, XD, KD = (1,0,0), (0,1,0), (0,0,1), (1,0,1), (0,1,1)
    all_rays = (X,K,D)
    large = (XD,KD,D)
    domains = [
        (1,(2,3,3),all_rays), (1,(3,3,3),all_rays),
        (1,(2,4,3),all_rays), (1,(3,4,3),all_rays),
        (2,(3,2,4),all_rays), (3,(3,3,4),all_rays),
        (4,(2,2,3),large), (5,(3,2,5),large),
        (5,(3,2,3),(X,D)), (5,(4,2,3),(X,D)),
        (6,(2,2,4),large), (7,(2,2,4),all_rays),
        (7,(2,5,4),(X,K,KD)), (8,(2,3,4),(X,KD,D))]
    proof = Path(__file__).with_name('Proof.md').read_text()
    raw = proof.split('| Table and conditions |')[1].split('\n\n')[0].splitlines()[2:]
    entries = [v.split('|')[-2].strip().strip('$').split(',') for v in raw]
    entries.insert(9, entries[8])
    assert len(entries) == len(domains)
    count = 0
    for (t, base, rays), tokens in zip(domains, entries):
        assert len(tokens) == len(table(t))
        for j, gs, v in rows(t, *base):
            count += 1
            token = tokens[j-1]
            row = table(t)[j-1]
            forms = row[1:] if isinstance(row[0], str) else row[5:]
            for r in rays:
                assert all(evaluate(z, *r)-z[3] >= 0 for z in forms)
            assert min(v) >= 0
            if token == r'\circ':
                continue
            if token == '*':
                assert any(a == 2 and all(evaluate(z, *r) == z[3] for r in rays)
                           for a, z in zip(v, forms))
            elif token == r'\text{adjacent}':
                assert abs(v[0]-v[1]) == 1 and forms[0][:3] == forms[1][:3]
            elif token.startswith('p_'):
                m = int(token[-1])-1
                assert v[m] % 2 == 0 and v[1-m] >= v[m]-1
                slopes = tuple(a-b for a, b in zip(forms[1-m], forms[m]))
                for r in rays:
                    assert evaluate(slopes, *r) >= slopes[3]
            else:
                assert len(token) == len(set(token)) == 2
                for z in token:
                    if z in 'GH':
                        h = gs['GH'.index(z)]
                        assert len(h) == 2 and h[0]*h[1] % 2 == 1
                    else:
                        assert v[int(z)-1] % 2 == 0
    print('printed rows checked on affine domains', count)



def main():
    printed()
    direct = defaultdict(list)
    counts = Counter()
    for x, k, d in product(range(2, 26), range(2, 26), range(3, 26)):
        t = choose(x, k, d)
        counts['triples'] += 1
        for j, gs, v in rows(t, x, k, d):
            for g in gs:
                if len(g) == 2:
                    assert min(g) >= 0
                else:
                    assert (g[1]-g[0]) % 2 == 0 and g[1] > g[0] >= g[2] >= 1
            if simple(gs, v):
                counts['simple'] += 1
                continue
            if t == 5 and k == 2 and j == 4:
                counts['short string'] += 1
                continue
            if t == 7 and j == 1 and x == 2:
                counts['extra string'] += 1
                continue
            assert (t, j) in {(1, 2), (1, 4), (1, 6), (7, 1), (7, 5), (7, 7)}
            even = [r for r in v if r % 2 == 0]
            assert len(even) == 1 and len(v) == 2
            J = 2*even[0] - sum(v) - 3
            assert J >= 0 and J % 2 == 0
            if any(lemma(g, J) for g in gs):
                counts['central concavity'] += 1
                continue
            direct[t, j].append((x, k, d))
            assert genuine(divide(numerator(gs, v)))
            counts['direct'] += 1
    for key, values in sorted(direct.items()):
        print('table and row', key, 'X k d', *values)
    for key, value in sorted(counts.items()):
        print(key, value)


if __name__ == '__main__':
    main()
