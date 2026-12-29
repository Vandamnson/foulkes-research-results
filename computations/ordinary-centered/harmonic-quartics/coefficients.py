"""Check the stripped binary character, the cost transform and finite inequalities."""


def rows(n, stripped):
    width = 2 * n + 1
    table = [[0] * width for _ in range(n + 1)]
    table[0][n] = 1
    for i in range(1 if stripped else 2, n + 1 if stripped else n + 2):
        for j in range(-1, i + 1):
            if stripped and i == 1 and j >= 0:
                continue
            step = i if stripped else i + j
            # |j| <= step, so this table covers all reachable states.
            for d in range(step, n + 1):
                old = table[d - step]
                new = table[d]
                for h in range(n - (d-step), n + d - step + 1):
                    new[h+j] += old[h]
    return table


def unstripped(b):
    # Before Koszul multiplication, count b indistinguishable sites by
    # total negative degree and second letter of the binary alphabet.
    f = {(0, 0, 0): 1}
    for i in range(b + 1):
        for j in range(i + 2):
            for (r, d, y), val in list(f.items()):
                for h in range(1, b - r + 1):
                    if d + h*i > b:
                        break
                    key = (r+h, d+h*i, y+h*j)
                    f[key] = f.get(key, 0) + val

    def weight(d, y):
        return (f.get((b, d, y), 0) - f.get((b, d-1, y), 0)
                - f.get((b, d-1, y-1), 0) + f.get((b, d-2, y-1), 0))

    return [weight(d, d) - weight(d, d-1) for d in range(b + 1)]


N = 198
A = rows(N, True)


def target(b, d):
    shift = b - d + 1
    assert 0 <= d <= min(b, N)
    return A[d][N] - (A[d][N-shift] if shift <= d else 0)


for b in range(4, 19, 2):
    assert unstripped(b) == [target(b, d) for d in range(b + 1)]
print('unstripped binary and Koszul counts agree for even widths 4..18')

R = 70
h = rows(R, False)
total = [1] + [0] * R
for k in range(1, R + 1):
    for _ in range(k + 2 - max(2, (k + 1) // 2)):
        for d in range(k, R + 1):
            total[d] += total[d-k]
for d in range(R + 1):
    assert sum(h[d]) == total[d]
    for b in range(max(d, 4), 2*R + 1):
        l = b-d+1
        predicted = sum(h[d][R:])
        if d >= l:
            predicted -= sum(h[d-l][R-l:])
        assert target(b, d) == predicted
print('cost transform and total product agree through degree', R)

p = [1] + [0] * N
for k in range(2, N + 1):
    for d in range(k, N + 1):
        p[d] += p[d-k]
for b in (4, 6, 8):
    s = [p[d] - (b == d) for d in range(b + 1)]
    t = [target(b, d) for d in range(b + 1)]
    print('b', b, 'S', s, 'T', t)
    assert all(x <= y for x, y in zip(s, t))
    if b == 8:
        assert all(2*x <= y for x, y in zip(s[3:], t[3:]))

assert target(7, 7) == 3
assert target(10, 8) == 38
print('T_(10,8)', target(10, 8))
for d in range(9, N+1):
    assert target(d, d) >= 2*p[d]
print('T_(d,d) >= 2 p_{>=2}(d) for 9 <= d <=', N)
for d in (7, 9, 10, 20, 50, 100, 150, N):
    print('d', d, 'p_{>=2}(d)', p[d], 'T_(d,d)', target(d, d))
