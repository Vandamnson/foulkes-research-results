"""Independent extraction of occupied numerators and ordinary comparisons."""
import sys
from math import comb
from functools import cache
from algebra import G, clean, total, prod, bracket, E, genuine, relation, comparison
from hooks import hook
sys.path.insert(0, "../root-contraction")
import involution
assert __debug__


def check(v, w):
    nu = (3,)*v+(2,)*w
    M = v+w+2
    top = min(sum(nu), M+max(3, v+1))
    H = top+2
    involution.BITS = comb(comb(H+1+len(nu), H)+H-1, H).bit_length()+1
    involution.B = 1 << involution.BITS

    @cache
    def K(n, c):
        if n < M or c < 2:
            return ()
        return clean(involution.direct(n, c, nu))

    def occupied(s, c):
        if c < 2:
            return ()
        J = s-M
        p = total((prod(E(c+1, j), K(s-j, c)), (-1)**j) for j in range(J+1))
        if v < J <= c:
            p = total([(p, 1), (prod(E(c, J), bracket(M*(c-2)+v+1-J)), (-1)**(J-v))])
        return genuine(p)

    for s in range(M, top+1):
        J = s-M
        p = [occupied(s, c) for c in range(s+3)]
        rel = {s-h: (f, sign) for h, f, sign in relation(v, w, J)}
        for g in range(2, s+3):
            t = [(prod(E(s+1, j), p[g-j]), (-1)**j) for j in range(g-1)]
            if g in rel:
                f, sign = rel[g]
                t.append((f, -sign))
            free = genuine(total(t))
            if J == 0 or g >= s:
                assert not free, (v, w, J, g)
            if g == s-1 and J >= 1:
                l = s-v-2*w-1
                expected = tuple(hook(v, l)) if 0 <= l < min(4, v) else ()
                assert free == expected, (v, w, J, g, free, expected)
    tests = 0
    for a in range(M+1, H):
        for b in range(a+1, H+1):
            ordinary = genuine(total([(K(b, a), 1), (K(a, b), -1)]))
            R0 = comparison(v, w, 0, a-M, b-M)
            R1 = comparison(v, w, 1, a-M-1, b-M-1)
            genuine(total([(ordinary, 1), (R0, -1), (R1, -1)]))
            tests += 1
    print("v,w", v, w, "sites through", top, "ordinary tests", tests, flush=True)
    involution.partial.cache_clear()
    involution.coeff.cache_clear()


if __name__ == "__main__":
    for v, w in [(1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1), (4, 2)]:
        check(v, w)
