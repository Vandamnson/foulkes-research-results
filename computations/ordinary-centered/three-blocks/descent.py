"""Check the two degree pairs using mixed Cauchy and alternant extraction."""
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path
import sys
assert __debug__
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three-receivers"))
from alternants import coeff, predecessors, schur


def partitions(c,lo=1):
    if not c:
        yield ()
    for h in range(lo,c+1):
        for rest in partitions(c-h,h):
            yield (h,)+rest


@cache
def positive(x, plain, groups):
    # Coefficient after multiplying h_plain[h_4] by the indicated
    # h_m[h_d]. Peel each h_m by Newton, alternating residues.
    if not groups:
        assert sum(x) == 4*plain + 10
        return schur(x,4)
    d,m = groups[0]
    ans = 0
    for j in range(1,m+1):
        rest = groups[1:] if m == j else ((d,m-j),)+groups[1:]
        ans += sum(sign*positive(y,plain,rest)
                   for sign,y in predecessors(x,j,d))
    n,rem = divmod(ans,m)
    assert rem == 0 and n >= 0
    return n


def target(b,c):
    # Positive shape (b,b,b,b,c), one negative row of size c.
    # The incidence correction contributes (-1)^i e_i by Koszul.
    shifted = (b+4,b+3,b+2,b+1,c)
    v = 0
    for i in range(min(5,c)+1):
        for subset in combinations(range(5),i):
            x = tuple(h-(j in subset) for j,h in enumerate(shifted))
            if min(x) < 0 or len(set(x)) != 5:
                continue
            for mu in partitions(c-i):
                groups = tuple((4+h,m) for h,m in Counter(mu).items())
                v += (-1)**i * positive(x,b-len(mu),groups)
    assert v >= 0
    return v


def pair(b,c):
    a = b-4
    # The scalar mixed source uses elementary symmetric generators
    # of degrees 2 through a after imposing sum z_i = 0.
    s = sum(max(mu,default=0) <= a for mu in partitions(c,2))
    t = target(b,c)
    if b == 8:
        lam = (8+c,8,8,8-c)
        assert (s,t) == (coeff(lam,8),coeff(lam,4))
    return s,t


for b, max_c in [(16,3), (20,7)]:
    for c in range(max_c+1):
        small_s,small_t = pair(b-8,c)
        large_s,large_t = pair(b,c)
        H = sum(len(mu)<=3 for mu in partitions(c,2))
        assert H <= small_s and large_t-large_s >= small_t-small_s
        if b == 16 and c == 2:
            assert (small_s,small_t,H) == (1,10,1)
        print(f"b={b} c={c} H={H} smaller=({small_s},{small_t}) "
              f"larger=({large_s},{large_t})", flush=True)
