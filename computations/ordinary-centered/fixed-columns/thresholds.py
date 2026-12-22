"""Specialize the all-deficit character to one ordinary and one odd letter.

For a hook (A,1^j) the Schur value is (x+y)*x^(A-1)*y^j. Other nonempty
shapes vanish. Extract by dividing by 1+y/x. See REVIEW.md.
"""
from collections import defaultdict
from functools import cache
from math import comb
from ratios import gaussian

assert __debug__


def hook(n, f, d, A, j, upper):
    m = f-d+1
    R = n-A-j
    assert min(m, R, A) > 0 and 0 <= j < d and d % 2
    lowest = d+comb(R, 2)
    K = upper-lowest
    assert K >= 0
    # Bound the final signed digits by allowing repetitions of all colors
    # at all levels and all shifts from the three crossing factors.
    colors = 2*(j+1)*(m+j+1)
    bound = 8*(n+1)*(j+1)*comb(colors+n, n)
    bits = ((bound.bit_length()+10)//8)*8
    q = 1 << bits
    mask = (1 << ((K+1)*bits))-1

    @cache
    def string(length, count, exterior, offset=0):
        if count < 0 or (exterior and count > length):
            return 0
        shift = comb(count, 2)-offset if exterior else 0
        assert shift >= 0
        if shift > K:
            return 0
        coeff = gaussian(length-count if exterior else length-1, count, K-shift)
        data = b"".join(x.to_bytes(bits//8, "little") for x in coeff)
        return int.from_bytes(data, "little") << (bits*shift)

    # Use masks x^u y^i, u=0,1 and i>=1. The parity is 1-u.
    data = {(0, 0, 0): 1}
    for i in range(1, j+1):
        for u in (0, 1):
            nxt = defaultdict(int)
            for (a, b, r), val in data.items():
                for v in range((j-b)//i+1):
                    key = a+u*v, b+i*v, r+v
                    nxt[key] += val*string(m+u+i, v, not u)
            data = {key: val & mask for key, val in nxt.items()}
    out = 0
    for (a, b, r), val in data.items():
        for h, coeff in enumerate((1, -1-q, q)):
            # (1-y)(1-qy) and 1/(1+y/x)
            t = j-h-b
            if t < 0:
                continue
            for v in range(A+t-a+1):
                ell = A+t-a-v
                k = n-r-ell
                assert k >= R
                if comb(k, 2)-comb(R, 2) > K:
                    break
                term = (val*string(m+1, ell, False)) & mask
                term = (term*string(m, k, True, comb(R, 2))) & mask
                term *= (-1)**(t+v)*coeff*((q**(v+1)-1)//(q-1))
                out = (out+term) & mask
    out = ((1-q)*out) & mask
    digits = [0]*lowest
    for _ in range(K+1):
        x = out % q
        if 2*x >= q:
            x -= q
        digits.append(x)
        out = (out-x)//q
    return digits


def test(a, d, t):
    b = a+1
    h = (a-2,)*(d-1)+(t,)
    R = sum(h)-(d-1)*b+2*d
    assert R == t+3-d
    assert d <= 2*R+2 and R >= 3 and a >= t+d
    costs = [d+comb(R+u, 2)+comb(d-2*u, 2)+comb(u, 2) for u in range(d//2+1)]
    target = min(costs)
    minimizing = [u for u, v in enumerate(costs) if v == target]
    source = d+comb(t+2, 2)
    end = source+4
    assert 2*end+sum(h) <= a*b
    T = hook(b, a, d, a-1-t, d-1, end)
    S = hook(a, b, d, a-2-t, 0, end)
    assert all(x >= 0 and y >= 0 for x, y in zip(T, S))
    assert S.index(1) == source and not any(S[:source])
    assert T[target]-S[target] == len(minimizing)
    assert all((x > y if B >= target else x == y) for B, (x, y) in enumerate(zip(T, S)))
    print("width", d, "a", a, "last height", t, "singleton threshold", costs[0],
          "minimizers", minimizing, "strict from", target, "through", end,
          "source starts", source, "T there", T[source])
    return T[source]


if __name__ == "__main__":
    # Width-three values also computed in the earlier direct eight-type expansion.
    assert test(18, 3, 4) == 124
    assert test(30, 3, 8) == 4792
    for case in ((26, 5, 10), (40, 5, 16), (32, 7, 12), (58, 7, 21), (38, 9, 14),
                 (22, 5, 9), (25, 7, 9), (30, 9, 15), (41, 11, 15)):
        test(*case)
