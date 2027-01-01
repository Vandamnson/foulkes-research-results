"""Check the exact threshold and construct its witnesses using the tail statistics."""

assert __debug__


def verify(m, d):
    D = d + 2*(d % 2 == 0)
    q = max(2*D+2, D+14)
    n = (5*D+q-1)//2
    assert q-2 <= 5*D <= 3*(q-2)
    threshold = 2*D+n-d
    if D >= 12:
        assert threshold == (11*D+1)//2-d
    if m < threshold:
        assert 2*(m+d-2*D)-q+2 < 5*D
        return False
    k = m+d-n
    tail = (q,n-q+4) + (2,)*(k-2) + (1,)*(n-d)
    assert len(tail) == m and sum(tail) == 2*m+d
    assert all(i >= j >= 1 for i,j in zip(tail,tail[1:]))
    N = sum(max(0,i-2) for i in tail)
    C = sum(max(0,i-2) for i in tail[1:])
    assert N+C >= 5*D and N == n
    assert tail[0] == q and sum(i>=2 for i in tail) == k >= 2*D
    a, b = m+2, m+3
    B = (a*b-sum(tail))//2
    A = a*b-sum(tail)-B
    assert A >= B >= q
    if d == 13 and m == 59:
        assert (A,B) == (1826,1825) and (a,b) == (61,62)
        assert tail == (28,22) + (2,)*24 + (1,)*33
        assert m < 5*d-1 and q < 3*d-1
    return True


if __name__ == "__main__":
    tests = found = 0
    for d in range(3,401):
        D = d + 2*(d % 2 == 0)
        edge = (11*D+1)//2-d
        for m in sorted({48,49,59} | set(range(max(48,edge-1),edge+3))):
            tests += 1
            found += verify(m,d)
    print(tests,"length and excess pairs,",found,"constructed witnesses")
    print("Checked the example at orders 61 and 62")
