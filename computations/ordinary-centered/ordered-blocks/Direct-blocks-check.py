"""Finite tests for the two counting arguments in Direct-blocks.md, plus arithmetic."""
from itertools import product, combinations_with_replacement
from random import Random

def words(seed=13517):
    rng = Random(seed)
    checks = exact = 0
    for k in range(1, 5):
        # Keep the word lengths quite short, but enforce the stated separation.
        for trial in range(8):
            D = 1 + trial % 2
            blocks = [set(range(48*i, 48*(i+1))) for i in range(k + 1)]
            codes = []
            for block in blocks:
                ws = []
                while len(ws) < 4:
                    z = set(rng.sample(sorted(block), 3*D+3))
                    if all(len(z-u) > 2*D for u in ws):
                        ws.append(z)
                codes.extend(ws)
            desired = tuple(4*i for i in range(k))
            universe = set.union(*blocks)
            targets = set.union(*(codes[i] for i in desired))
            data = [set(rng.sample(sorted(universe - (targets if i in desired else code)), D))
                    for i, code in enumerate(codes)]
            symbols = [c | d for c, d in zip(codes, data)]
            for s in range(1, k+1):
                for chosen in combinations_with_replacement(range(len(codes)), s):
                    ok = targets <= set.union(*(symbols[i] for i in chosen))
                    assert ok == (chosen == desired)
                    checks += 1
                    exact += int(ok)
    return checks, exact

def cores():
    checks = exact = 0
    for w in range(1, 5):
        n = w + 1
        for bits in range(1, 5):
            for cols in product(range(2**bits), repeat=n):
                # For each bit the count at each letter must be at least w.
                ok = all(len({(i + (v >> h & 1)) % n for i, v in enumerate(cols)}) == n
                         for h in range(bits))
                assert ok == (len(set(cols)) == 1)
                checks += 1
                exact += int(ok)
    return checks, exact

def constants():
    checks = 0
    for m,J,H in product((0,1,2,5,16), (2,4,8,32,256), (1,2,3,6,20)):
        W = m+1
        M = W*J
        R = 5*W+1
        D = H
        assert (W+1)*(H+1)+2*(H+2)*R+1+H <= 42*W*H
        # q/H chosen to be a power of two for exact integer estimates
        z = 0
        while True:
            z += 1
            q = H << z
            L = 32*D*(z+2)
            P = 2*L+48*W*H
            E = M*P
            if q >= 64*(W+1)*E:
                break
        assert 48*E < q
        assert (W+1)*(8*E+6*E+2)+E < q
        assert (q-H) > (W+1)*(6*E+2)
        assert 6*(W+1)*E + M*P + M*H < q
        assert 2*L-D-3 >= H+1
        assert 2*L-2*D-3 >= L
        # The dimension estimate after replacing each binomial(q,H) by q**H.
        dimlog = 2*M.bit_length() + W*((8*J).bit_length() + H) + M*H*(1+q.bit_length())
        assert dimlog + 10 < E
        # Upper estimate using q+D < 2q instead of evaluating huge binomials.
        logcount = (2*D+2)*(q.bit_length()+1)
        assert logcount <= 8*D*(z+2)
        # Union bound using 8 instead of 14.
        c = 2*L-2*D-3
        assert 1+logcount+c < 3*(c-2*D)
        checks += 1
    return checks

if __name__ == "__main__":
    print("Small-variable coverage tests and exact matches", words())
    print("Core omission tests and exact matches", cores())
    print("Parameter checks", constants())
