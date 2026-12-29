"""Enumerate all truncated counts for four rank-three model tests.

There are p=3-m forced permanent labels, one per center coordinate.
Each of the remaining m coordinates can occur only as its own pure
powers through degree m. Thus each coordinate gives a partition of
k into parts <=m. The three coordinates use separate labels. Each
resulting tuple occurs, by arranging one letter per coordinate in
each determinant, since the designated term then has coefficient ±1.
These are tests for the selection argument only.
"""


def partitions(k, limit):
    if not k:
        yield ()
    for i in range(1, min(k, limit)+1):
        for tail in partitions(k-i, i):
            yield (i,)+tail


def counts(k, m, depth):
    p = 3-m
    base = {(p,)*depth}
    rows = [tuple(sum(i >= j for i in parts) for j in range(1, depth+1))
            for parts in partitions(k, m)]
    for _ in range(m):
        base = {tuple(a+b for a, b in zip(A, B)) for A in base for B in rows}
    return base


def select(k, m, caps):
    D = len(caps)
    profiles = counts(k, m, D)
    weights = []
    for _ in range(D):
        weights.append(4*(D+1)*(1+sum(weights))+1)
    H = lambda N: 3*k-sum(max(0, n-k+1) for n in N)
    for j in range(D):
        def score(N):
            return (100*(H(N)+sum(weights[i]*min(caps[i], N[i])
                                  for i in range(j+1)))+sum(N))
        best = max(map(score, profiles))
        winners = [N for N in profiles if score(N) == best]
        if max(N[j] for N in winners) < caps[j]:
            assert j == m
            for N in winners:
                assert N[j] == 3-m
                if m:
                    assert N[m-1] >= caps[m-1]
                assert H(N) >= 3*k-9
            return len(profiles), len(winners)
    raise AssertionError("did not stop")


if __name__ == "__main__":
    for m in range(4):
        totals = [select(k, m, (9, 8, 7, 6)) for k in range(12, 25)]
        print("m", m, "p", 3-m, "stop", m+1, "profiles", sum(n for n, _ in totals),
              "optimizers", sum(n for _, n in totals))
