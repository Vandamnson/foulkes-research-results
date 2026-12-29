"""Enumerate squarefree mark types and check the high-degree growth step."""
from collections import Counter
from itertools import product


def one_list(r, start, s, normal, extra, totals):
    k = len(start)-s
    assert sum(start) == k*r and min(start or [r]) >= r-1
    h = r + 1
    n = len(start)
    target = [1]*n + [0]*(h+s) + [1]*extra
    auxiliary = [d+i for d, i in zip(start + [r]*(h+s+extra), target, strict=True)]
    main = [h]*normal
    raw = auxiliary + main + [h]
    u = len(raw)-1
    m = len(auxiliary)
    heavy = {i for i, d in enumerate(start) if d >= h}
    K = k + h+s+extra + normal
    assert sum(raw) == K*h
    D = 75
    assert D-1-s > 0
    donors = [D]*(D-1-s) + [D+r]*(h+s)
    assert len(donors) == D+r and all(v > i for i, v in enumerate(donors))
    for w in range(-1, u+1):  # -1 is the external receiver
        wm = m <= w < u
        for missing in range(normal+1-int(wm)):
            main_exponents = [h]*wm + [0]*missing + [1]*(normal-int(wm)-missing)
            sum_m = sum(main_exponents)
            for ux in ((h,) if w == u else (0, 1)):
                degree_needed = K - sum_m - ux
                if not 0 <= degree_needed <= sum(auxiliary):
                    continue
                # Only the distinction between chosen and unchosen matters
                # within a class of identical slots.
                counts = Counter((d, target[i]) for i, d in enumerate(auxiliary) if i != w)
                fixed = auxiliary[w] if 0 <= w < m else 0
                for marks in product(*(range(t+1) for t in counts.values())):
                    if fixed + sum(marks) != degree_needed:
                        continue
                    exact = w == u and not missing and all(
                        t == count*flag for t, ((_, flag), count)
                        in zip(marks, counts.items()))
                    lines = (
                        not wm and not missing and w == u and not exact,
                        not wm and not missing and ux == 1,
                        not wm and not missing and ux == 0 and w in heavy,
                        not wm and missing == 1 and ux == 1 and w in heavy,
                        wm and not missing and ux == 1)
                    if any(lines):
                        totals['zero '+str(lines.index(True)+1)] += 1
                        continue
                    old = [h-x for x in main_exponents if x != h]
                    if w != u:
                        old.append(h-ux)
                    for ((d, _), count), t in zip(counts.items(), marks):
                        old.extend([d-1]*t + [d]*(count-t))
                    assert sum(old) == r*K
                    assert len(old)-K == s+int(w == -1)
                    assert min(old) >= r-1 and max(old) <= 1+max([r]+start)
                    if exact:
                        assert sorted(old) == sorted(start+[r]*(h+s+extra+normal))
                        totals['prescribed'] += 1
                    else:
                        assert sum(d >= h for d in old) > len(heavy)
                        totals['growth outside' if w == -1 else 'growth inside'] += 1


if __name__ == '__main__':
    totals = Counter()
    for r in range(2, 7):
        profiles = [([], 0), ([r]*3, 0), ([r+1, r, r-1, r], 0),
                    ([r-1]*r+[r]*2, 1), ([r+1]+[r-1]*(r+1), 1),
                    ([r+2]+[r-1]*(r+2), 1), ([r-1]*(2*r), 2)]
        for start, s in profiles:
            for extra in (0, 2):
                one_list(r, start, s, r+2, extra, totals)
    assert len(totals) == 8
    for key, n in sorted(totals.items()):
        print(key, n)
