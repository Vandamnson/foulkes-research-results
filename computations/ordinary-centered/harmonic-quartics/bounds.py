"""Integer certificate for the unrestricted range of the quartic lower bound."""


def euler(n, colors):
    a = [1] + [0] * n
    for i in range(1, n + 1):
        for _ in range(colors(i)):
            for j in range(i, n + 1):
                a[j] += a[j - i]
    return a


def logs(n, colors):
    a = [0] * (n + 1)
    for i in range(1, n + 1):
        for j in range(i, n + 1, i):
            a[j] += i * colors(i)
    return a


def recurrence(n, colors):
    c = logs(n, colors)
    a = [1]
    for k in range(1, n + 1):
        value, rem = divmod(sum(c[j] * a[k - j] for j in range(1, k + 1)), k)
        assert rem == 0
        a.append(value)
    return a


def ca(k):
    return k // 2


def cb(k):
    return 2 + (k == 1)


a = recurrence(500, ca)
b = recurrence(503, cb)
assert a[:201] == euler(200, ca)
assert b == euler(503, cb)
assert all(a[n] >= 2 * b[n + 3] for n in range(180, 501))
print('A_m >= 2 B_(m+3) verified from 180 through 500')
print('A_180, B_183:', a[180], b[183])
assert b[363] >= 10 * 364 * sum(b[:183])
print('floor of B_363 / (364 sum_{i<183} B_i):', b[363] // (364 * sum(b[:183])))
la, lb = logs(60, ca), logs(60, cb)
loss = sum(max(0, 2*y - x) for x, y in zip(la, lb))
assert loss == 167
print('logarithmic derivative deficit through 60:', loss)
p = euler(370, lambda i: 1)
for m in range(96, 180):
    for d in (2 * m, 2 * m + 7):
        assert a[m] >= 2 * (p[d] - p[d - 1])
print('A_m >= 2 p_{>=2}(d) for d=2m,2m+7 from m=96 through 179')

# The beta-set bound at both parities. The fixed offset 3 is for 2m+7.
for d in range(370):
    assert p[d] <= b[d // 2]
    assert p[d] == sum(
        (b[k] - (b[k-1] if k else 0))
        for s in range(-20, 21)
        if (core := s * (2*s - 1)) <= d and (d-core) % 2 == 0
        for k in [(d-core)//2])
print('two-quotient identity and bound verified through 369')
