"""Finite certificates and identity tests for shifted Koszul syzygies.
Run with ORDINARY_ROOT pointing at ordinary-centered when in scratch.
"""
import ast
import os
import sys
from pathlib import Path

root = Path(os.environ.get("ORDINARY_ROOT", Path(__file__).resolve().parent.parent))
sys.dont_write_bytecode = True
for name in ("root-contraction", "odd-exterior", "first-site", "hook-coefficients"):
    sys.path.insert(0, str(root / name))
from cluster import add, hw
from gaussian import G, mul
from profiles import Profile
from bounds import certify


def product(*factors):
    a = (1,)
    for f in factors:
        b = (1,)*f if isinstance(f, int) else f
        assert min(a, default=0) >= 0 and min(b, default=0) >= 0
        if not any(b):
            return ()
        a = mul(a, b)
    return a


def signed(a, *factors):
    return add(product(tuple(max(x, 0) for x in a), *factors),
               product(tuple(max(-x, 0) for x in a), *factors), -1)


def valid(a):
    return a == a[::-1] and min(hw(a).values(), default=0) >= 0


def exterior(D, j):
    return G(j, D-j)


def step(D, x, i):
    return add(exterior(D, x+i), exterior(D, x-i), -1)


def hooks(D, x, h, v):
    a = ()
    for i in range(h-v, h+1):
        a = add(a, signed(step(D,x,i), G(h-i, D-1)), (-1)**(i-h+v))
    return a


def pairs():
    p = ast.literal_eval((root / "adjacent-twists" / "spectrum.txt").read_text().splitlines()[2])
    assert len(p) == len(set(p)) == 40
    return sorted(set(p + [pair[::-1] for pair in p]))

def finite():
    first = later = losses = tail = 0
    for n,P in pairs():
        for D in range(3, P-1, 2):
            h = P-D
            for x in range(1, 1+D//2):
                for i in range(1, 1+min(x, max(1,h-2))):
                    a = signed(step(D,x,i), G(n,P))
                    if i == 1:
                        first += 1
                        m = hw(a)
                        loss = max(0, -m.get(0,0))
                        m.pop(0,None)
                        assert min(m.values(), default=0) >= 0
                        assert min(m.get(2,0), m.get(4,0)) >= loss
                        losses += int(loss>0)
                    else:
                        later += 1
                        assert valid(a)
                for v in range(2,h):
                    if x <= h-v-1:
                        continue
                    assert valid(signed(hooks(D,x,h,v), G(n,P)))
                    tail += 1
    print("Gaussian exceptions, earlier layers", first, later, "scalar losses", losses)
    print("Gaussian exceptions, terminal sums", tail)
    short = exterior_pairs = 0
    for D in range(3,45,2):
        for x in range(1,1+D//2):
            for i in range(1,x+1):
                assert valid(hooks(D,x,i+1,1))
                exterior_pairs += 1
            if D-2*x >= 3:
                m = hw(step(D,x,1))
                for r in (0,4,2):
                    copies = max(0, -m.get(r,0))
                    m[r] = m.get(r,0)+copies
                    m[r+2] = m.get(r+2,0)-copies
                    if r:
                        m[r-2] = m.get(r-2,0)-copies
                assert min(m.values()) >= 0
                short += 1
    print("small exterior pairs", exterior_pairs, "gaps at least three", short)


def unbounded():
    for r in (2,3):
        for S in range(31,42):
            assert certify(Profile(0, S-r, r, 1), 'F') is True
        print("step profiles at r",r, "and S from 31 to 41 verified")


def hook(t,j,i):
    # S_(t,1^j) U_i
    answer = ()
    for k in range(j+1):
        answer = add(answer, product(exterior(i+1,j-k), G(i,t+k)), (-1)**k)
    assert valid(answer)
    return answer


def summand(i,s,D,h,v):
    P, H = D+h, h-i
    a = ()
    for j in range(v+1):
        a = add(a, product(G(s-i-j,P), G(j,P-i-j-1), hook(H-v,v-j,i)))
    if v == i == 1:
        b = add(product(h-2, s, G(s-1,P-1)), product(D, G(s-2,P)))
        assert hw(a) == hw(b)
    return a


def examples():
    count = layers = 0
    for h in range(2,9):
        for c in (5,6,7):
            s = h+c
            for D in range(1,17):
                for x in range((D+1)//2):
                    y = D-x
                    for v in range(1,h):
                        a = ()
                        for j in range(v+1):
                            t = h-j
                            b = add(product(G(s+x,y), G(s,x+t)),
                                    product(G(s+y,x), G(s,y+t)), -1)
                            a = add(a, signed(b,exterior(s+1,j)), (-1)**(v-j))
                        b = signed(hooks(D,x,h,v),G(c,D+h))
                        if D%2:
                            assert valid(b)
                        for i in range(1,h-v):
                            val = signed(step(D,x,i),summand(i,s,D,h,v))
                            if D%2:
                                assert valid(val)
                                layers += 1
                            b = add(b,val)
                        assert hw(a) == hw(b) and valid(a)
                        count += 1
    print("identity tests", count, "odd early signs", layers)


if __name__ == '__main__':
    assert __debug__
    finite()
    unbounded()
    examples()
