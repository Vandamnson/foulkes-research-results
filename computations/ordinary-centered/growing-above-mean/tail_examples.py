"""Check the shape construction and the sharp existence threshold."""
from itertools import chain

assert __debug__


def params(d):
    D = d + 2*(d % 2 == 0)
    q = max(3*D-1, 2*D+8)
    n = (5*D+q-1)//2
    return D, q, n


def witness(m,d):
    D, q, n = params(d)
    prediction = m >= (5*d-1 if d%2 else 5*d+11)
    assert prediction == (m >= n+2*D-d)
    if not prediction:
        assert m+d-2*D < 4*D-1
        return False
    k = m+d-n
    assert k >= 2*D
    tail = (q,n-q+4) + (2,)*(k-2) + (1,)*(n-d)
    assert len(tail) == m and sum(tail) == 2*m+d
    assert all(i>=j>=1 for i,j in zip(tail,tail[1:]))
    N = sum(max(0,i-2) for i in tail)
    C = sum(max(0,i-2) for i in tail[1:])
    assert N+C >= 5*D and N == n and tail[0] == q
    assert sum(i>=2 for i in tail) == k
    if d == 11 and m == 54:
        assert sum((1537,1536) + tail) == 56*57 and tail[:2] == (32,15)
    return True


if __name__ == "__main__":
    tests = found = 0
    for d in range(3,401):
        edge = 5*d-1+12*(d%2==0)
        for m in sorted(set(chain([48,49,54], range(max(48,edge-1),edge+3)))):
            tests += 1
            found += witness(m,d)
    print(tests, "length and excess pairs,", found, "constructed witnesses")
    print("Checked the example at orders 56 and 57")
