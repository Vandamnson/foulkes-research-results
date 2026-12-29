"""Check the receiver selection independently from the profile formulas.
Changes use actual column degrees.  Each representative has enough
unchanged main labels to realize the chosen local pattern.
"""
from collections import Counter
from itertools import product

def stats(cols):
    sup = len([d for d in cols if d])
    H = sum(d >= 3 for d in cols)
    R = sum(d >= 2 for d in cols)
    v = sum(max(d-2, 0) for d in cols)
    return sup, H, R, v

def run(tau, a0, q, mode):
    assert tau == q-3-a0
    # Local changes on arbitrarily many fixed labels.  Keep k as offset,
    # since calculating count differences cancels unchanged positions.
    seen = Counter()
    witnesses = set()
    for w in ('u', 'main', 'j', 'i', 'one', 'out'):
        if (w == 'i' and q == 0) or (w == 'j' and a0 == 0):
            continue
        ed = {'u': (0,3), 'one': (1,0), 'i': (2,0), 'j': (1,1), 'out': (0,0)}
        for d in range(2,13) if w == 'main' else (ed[w][0],):
            old, intended = (d,1) if w == 'main' else ed[w]
            for eps, m, gamma, x in product((3,) if w == 'u' else (0,1),
                                              range(15), range(a0+1-(w=='j')),
                                              range(q+1-(w=='i'))):
                # The receiver itself uses its output degree.  Relative to
                # the target there are old extra units at that column.
                y = 3 - eps - old + m + gamma - x
                if y < 0:
                    continue
                for m2 in range(m+1):
                    org = [2]*m2 + [3]*(m-m2) + [1]*gamma + [2]*x + [1]*y
                    new = [3]*m2 + [4]*(m-m2) + [2]*gamma + [1]*x + [0]*y
                    if w != 'u':
                        org += [old]
                        new += [3-eps]
                    assert sum(org) == sum(new)
                    so, ho, ro, vo = stats(org)
                    sn, hn, rn, vn = stats(new)
                    tp = tau + rn - ro
                    assert sn - so == - (tp-tau) - (vn-vo)
                    if w in ('u','main'):
                        assert sn-so == -y and tp == tau+gamma-x
                    else:
                        assert tp == tau + 1 - (w=='i') + gamma - x
                        assert vn-vo == m + 1-eps
                    if mode == 'support':
                        ruled = (-sn,tp,hn) > (-so,tau,ho) or tp >= -4
                    else:
                        assert tp >= -4
                        ruled = (vn+min(0,tp+2),hn,tp) > (vo+min(0,tau+2),ho,tau)
                    if ruled:
                        seen['extremum'] += 1
                        continue
                    if w == 'u':
                        assert not y and not m2
                        if not (gamma or x or m):
                            seen['target'] += 1
                        else:
                            assert mode != 'support'
                            seen['auxiliary'] += 1
                    elif w == 'main':
                        assert y == 0 and m < d
                        assert m2 <= eps and (not m2 or d >= 3)
                        if mode == 'support':
                            assert gamma == 0
                        seen['main'] += 1
                    else:
                        assert mode != 'support'
                        assert m == 0 and eps == 1
                        assert x+(w=='i') >= 1
                        ordinary = y + (w == 'one')
                        total = ordinary + x + 2*(w=='i')
                        assert ordinary <= 1 and total <= 2
                        seen['other'] += 1
                    witnesses.add(w)
    assert seen['target'] == 1
    return seen, witnesses

for mode,rows in [
    ('support', [(t,-t-3,0) for t in range(-11,-4)]),
    ('one auxiliary mark', [(-4,1,0),(-3,1,1)]),
    ('no auxiliary mark', [(t,0,t+3) for t in range(-2,14)])
]:
    totals, hits = Counter(), set()
    for row in rows:
        seen, kinds = run(*row,mode)
        totals += seen
        hits.update(kinds)
    print(mode, len(rows), 'profiles')
    print('  counts', sorted(totals.items()))
    print('  possible receivers before interpolation', sorted(hits))
print('Selection inequalities and the required coefficient conditions passed.')
