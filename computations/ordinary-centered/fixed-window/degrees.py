"""Check each pivot budget and polynomial growth inequality separately."""
from math import comb as C


def size(f, d):
    return C(f+d-1, d) if d >= 0 else 0


def compare(f, s, g):
    t, m = f-g, s-g
    p = {i: size(f, s+i) for i in range(-1, 5)}
    old = {i: size(t, m+i) for i in range(-1, 5)}
    diff = {i: p[i]-old[i] for i in p}
    assert all(3*old[i] <= p[i] for i in range(5))
    if s == 2:
        assert m in (0, 1) and p[-1] == f and old[-1] == m
        assert diff[0] >= 7 and diff[1] >= 8
    else:
        assert diff[-1] >= f and diff[0] >= 8
    assert diff[0] >= g and diff[1] >= f and p[1] > f
    empty = diff[0]-1-f*f if s >= 3 else None
    assert empty is None or empty > 0
    if s >= 3:
        assert 3*diff[0] >= 2*p[0]
        assert 3*p[1] >= 3*C(f+3, 4)
        assert 2*p[1] > 3*(f*f+C(t, 2)+3)
        assert C(f+4, 5) > 3*(4+f*f+C(t, 2))
    odd, even = [], []
    for k in {2, 3, 4, old[1]//2, old[1]}:
        if 2 <= k <= old[1]:
            assert C(k, 2)*diff[2] >= k*f+p[0]
            assert min(k*diff[0], k*diff[2]) >= f
            assert C(k, 2)*diff[1] >= k and diff[1] >= k
            loss = 1+f*f+(2+C(t, 2) if s >= 3 else 0)
            odd.append(k*(diff[1]-k)-loss)
    for l in {1, 2, 3, old[2]//2, old[2]}:
        if 1 <= l <= old[2]:
            assert diff[2] >= l and (l == 1 or C(l, 2)*diff[2] >= l)
            even.append(diff[0]+l*(diff[2]-l)-4-f*f-C(t, 2))
    assert min(odd+even) > 0
    for k in (3, 4, 5, 6, 32, 168, 999):
        assert C(k, 2)*(p[2]-2) > k*f
        assert C(k, 2)*min(diff[3], diff[1]) >= k
        for i in (2, 3):
            gain = C(k, i)*diff[i]-f*f-k*k-3-k//2-C(t, 2)
            assert gain > 0
            deg = i+min(s, 3)
            assert 2*C(k, i)*size(f, deg) > 3*(f*f+k*k+3+k//2+C(t, 2))
    return empty, min(odd), min(even)


def shifted(f, g):
    t = f-g
    G, P, A, Q = (size(f, j) for j in range(2, 6))
    G0, P0, A0, Q0 = (size(t, j-g) for j in range(2, 6))
    assert G >= 2*f+1 and 2*(G-G0) >= f
    assert P-P0 >= 3 and Q-Q0 >= Q0
    assert 2*(A-A0) >= f and A-A0 >= g
    assert 3*(f*f+6) < 4*P
    for h in {1, Q0//2, Q0}:
        if h > 0:
            assert 2*(P-P0)+h*(Q-Q0-h) > f*f+6
    return G-2*f-1, G-G0-2*f-1


if __name__ == "__main__":
    data = [compare(f, s, g) for f in range(4, 46)
            for s in range(2, max(3, f-2)) for g in range(1, s+1)]
    print("shift and gap lists", len(data))
    print("minimum empty, single and pair exponent margins",
          *(min(x for x in col if x is not None) for col in zip(*data)))
    tests = [shifted(f, g) for f in range(4, 101) for g in (1, 2)]
    print("two deficit columns", len(tests))
    print("least pair reserve, recording old pairs separately vs retaining them",
          *(min(col) for col in zip(*tests)))
