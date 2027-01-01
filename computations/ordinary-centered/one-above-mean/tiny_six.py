"""Exact short initial rows."""
from collections import Counter
from pathlib import Path
import sys

sys.dont_write_bytecode = True
root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / 'root-contraction'))
sys.path.insert(0, str(root / 'odd-exterior'))
import involution
from cluster import add, hw
from gaussian import G, mul

involution.BITS = 1024
involution.B = 1 << involution.BITS


def prod(*factors):
    a = (1,)
    for v in factors:
        a = mul(a, (1,)*v if isinstance(v, int) else v)
    return a


def smul(a, b):
    # Only the first factor can have signed weights.
    return add(mul(tuple(max(x, 0) for x in a), b) if max(a, default=0) > 0 else (),
               mul(tuple(max(-x, 0) for x in a), b) if min(a, default=0) < 0 else (), -1)


def genuine(a):
    assert a == a[::-1] and min(hw(a).values(), default=0) >= 0, hw(a)


def euler(n, c, nu):
    # All binary weights retained. Opposite binary roots are not included.
    delta = n*c - sum(nu)
    out = Counter()
    for tau, i in involution.strips(nu):
        for xi, j in involution.strips(tau):
            for k, v in enumerate(involution.partial(n, c, xi)):
                out[delta-2*(k-j)] += (-1)**(i+j)*v
    if not any(out.values()):
        return ()
    r = max(abs(idx) for idx, v in out.items() if v)
    assert (delta-r) % 2 == 0
    result = tuple(out[k] for k in range(r, -r-1, -2))
    assert result == result[::-1]
    return result


def births(s):
    rho = (5,) + (1,)*(s-6)
    out = []
    last = 0
    for M in range(2, 1+sum(rho)):
        A = sum((-1)**j*involution.partial(M, 5, xi)[0]
                for xi, j in involution.strips(rho))
        assert A >= last
        if A > last:
            out.append((M, A-last))
        last = A
    assert out == ([(3, 1), (5, 1)] if s == 6 else [(4, 1)])
    return out


def occupied(s, n, c):
    nu = (6,) + (2,)*(s-6) + (1,)*3
    f = ()
    for j in range(min(c+1, n)+1):
        f = add(f, smul(euler(n-j, c, nu), G(j, c+1-j)), (-1)**j)
    return f


def coeffs(s, n):
    starts = births(s)
    W = {}
    for g in range(n+1):
        a = occupied(s, n, g)
        for M, count in starts:
            J = n-M
            if 0 <= J <= s-2 and g >= J:
                B = prod((count,), G(J, g-J), M*g-J)
                a = add(a, B, (-1)**(s-2-J+1))
        for j, v in W.items():
            a = add(a, smul(v, G(n, g-j)), -1)
        W[g] = a
    return W


def strings(indices):
    result = ()
    for j in indices:
        result = add(result, (1,)*(j+1))
    return result


def pay(n, W):
    if n == 8:
        Q = tuple(-v for v in W[7])
        genuine(Q)
        genuine(add(W[5], Q, -1))
        return
    assert n == 9
    for i in range(1, 4):
        left = prod(W[4], G(i, 5-i))
        right = prod(W[5], G(i, 4-i))
        loss = prod(tuple(-v for v in W[6]), G(i, 3-i))
        genuine(loss)
        if i == 1:
            b = strings([9, 7, 5, 5, 3, 3, 1])
            a = add(loss, b, -1)
        elif i == 2:
            a = strings([13, 11, 9, 9, 7, 5])
            b = add(loss, a, -1)
        else:
            a, b = loss, ()
        genuine(a)
        genuine(b)
        genuine(add(left, prod(a, 3 if i == 2 else 1), -1))
        extra = strings([j+9-i for j, m in hw(b).items() for _ in range(m)])
        genuine(add(right, extra, -1))


def finite(n, W):
    cases = 0
    for D in range(1, 45):
        for x in range((D+1)//2):
            y = D-x
            result = ()
            for g, v in W.items():
                a = prod(G(n+x, y), G(n, x+n-g))
                b = prod(G(n+y, x), G(n, y+n-g))
                result = add(result, smul(v, a))
                result = add(result, smul(v, b), -1)
            genuine(result)
            cases += 1
    return cases


def run():
    for i, d in ((2, 3), (3, 15), (4, 3), (5, 9)):
        assert hw(G(2*i, d)).get(0, 0) > 0
    assert hw(G(7, 2)).get(2, 0) > 0
    cases = 0
    for s in (6, 7):
        print('s', s, 'starts', births(s))
        for n in range(s, 2*s-2):
            W = coeffs(s, n)
            print(n, {g: hw(v) for g, v in W.items() if hw(v)}, flush=True)
            for g, v in W.items():
                if g == n:
                    continue
                if n == s and g == 3:
                    assert hw(v) == {s-5: -1}
                elif s == 6 and (n, g) in ((8, 7), (9, 6)):
                    continue
                else:
                    genuine(v)
            if n == s:
                genuine(add(W[4], prod(s, s-5), -1))
            if n == s+1:
                assert hw(W[3]) == hw(prod(3, s-5))
            if s == 6 and n >= 8:
                pay(n, W)
                cases += finite(n, W)
            involution.coeff.cache_clear()
    print("small signed comparisons", cases)


if __name__ == "__main__":
    run()
