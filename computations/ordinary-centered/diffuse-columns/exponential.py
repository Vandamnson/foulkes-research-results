"""Local signed multiplier at a square in rank one, with both scalar parities."""
from decimal import Decimal as D, localcontext
from functools import cache
from itertools import product
from ratios import square, trans
assert __debug__


def shapes(i, j, v, m):
    # h_i h_j by horizontal Pieri. Add a vertical v-strip.
    for r in range(min(i, j)+1):
        a, b = i+j-r, r
        for x, y in product(range(2), repeat=2):
            tail = v-x-y
            if tail < 0 or a+x > m or a+x < b+y or (tail and b+y == 0):
                continue
            shape = tuple(h for h in (a+x, b+y)+(1,)*tail if h)
            if len(shape) <= m:
                yield shape


def calc(m, cap, parity):
    M = m*m
    F = M*(m+4)
    q = D(M)/D(M+1)
    L = -D(1)/q.ln()
    P = q**(parity*M)/(1-q**M)
    A = q**((1-parity)*M)/(1-q**M)
    limit = (-M*(2*P+A)/L).exp()

    @cache
    def removed(chi):
        return square(chi if parity else trans(chi), m, F, q)

    # The X and Z singleton alphabets have length F. The empty one
    # has length F+1. Use c=0 for even parity and c=1 for odd parity.
    def ratios(exterior, length, pure):
        values = [D(1)]
        for step in range(cap):
            k = M+step
            num = q**k-q**length if exterior else 1-q**(length+k)
            values.append(values[-1]*num/(1-q**(k+1))*(q if pure else 1))
        return values

    x = ratios(1-parity, F, False)
    empty = ratios(parity, F+1, parity == 0)
    total = D(0)
    absolute = D(0)
    for u in range(cap+1):
        for i in range(min(u, m)+1):
            for j in range(min(u-i, m)+1):
                v = u-i-j
                if v > m:
                    continue
                term = empty[i+j]*x[v]*q**(-j)*sum(removed(c) for c in shapes(i, j, v, m))
                assert term >= 0
                total += (-1)**u*term
                absolute += term
    print("e", parity, "side", m, "cut", cap, "signed", format(total, ".10f"),
          "prediction", format(limit, ".10f"), "absolute", format(absolute, ".10f"), flush=True)
    if m >= 128:
        assert abs(total-limit) < D(".005")*limit
    return total, limit


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 52
        for parity in [0, 1]:
            for m in [4, 8, 16, 32, 128, 512]:
                calc(m, min(3*m, 24), parity)
