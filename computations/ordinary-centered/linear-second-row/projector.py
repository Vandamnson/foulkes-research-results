"""Exact harmonic projection, power loss and joint rank tests for Section 4."""
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"singleton-angles"))
from angles import accumulate, highest, rank, transfer, weight_basis

assert __debug__


def harmonic(v, t):
    """Slot 1 is quadratic. transfer() uses DIVIDED powers."""
    out = v.copy()
    for j, c in [(1, -Q(1, t)), (2, Q(2, t*(t+1)))]:
        accumulate(out, transfer(transfer(v, 0, 1, j), 1, 0, j), c)
    assert not transfer(out, 0, 1, 1)
    return out


def basic(dim, end):
    checks = 0
    for t in range(2, end+1):
        # Monomial tests on every weight up to permutation.
        for a in range((t+2)//dim+1):
            rest = t+2-a
            for b in ([rest] if dim == 2 else range(a, rest//2+1)):
                wt = (a,b) if dim == 2 else (a,b,rest-b)
                images = []
                raised = []
                for m in weight_basis((t,2), wt):
                    v = {m:1}
                    p = harmonic(v, t)
                    assert harmonic(p,t) == p
                    images.append(p)
                    raised.append(transfer(v,0,1,1))
                    checks += 1
                assert rank(images)+rank(raised) == len(images)
                for m in weight_basis((t+1,1),wt):
                    assert not harmonic(transfer({m:1},1,0,1), t)
    print(f"Projector on {dim} letters through t={end}: {checks} monomials")


def incoming(t, xs, q, R, last=0):
    L = 16*R
    M = 32*L
    t = M-R if t is None else t
    assert t+R >= M and len(xs)+1 <= L//16
    assert 8 <= q <= R and 2*R <= 3*(q-1) and q <= min(xs) <= max(xs) <= 5*L
    wt = (t+R, sum(xs)+2-R-last)
    if last:
        wt += (last,)
    all_images, reduced, ranks = [], [], []
    for j in range(2,len(xs)+2):
        def source(power):
            profile = [t+power,2,*xs]
            profile[j] -= power
            return highest(tuple(profile),wt)
        full = source(q)
        projected = [harmonic(v,t+q) for v in full]
        images = [harmonic(transfer(v,j,0,q),t) for v in projected]
        assert images == [harmonic(transfer(v,j,0,q),t) for v in full]
        assert rank(projected) == rank(images) > 0
        weaker = [transfer(v,j,0,q-2) for v in source(q-2)]
        assert len(weaker) == rank(weaker+images) == rank(weaker)
        all_images.extend(images)
        reduced.extend(weaker)
        ranks.append(rank(images))
    assert rank(all_images) == sum(ranks)
    assert rank(reduced) == len(reduced)
    print(f"t={t}, degrees={xs}, q={q}, R={R}, weight={wt}: "
          f"joint harmonic rank {sum(ranks)} = {ranks}, reduced-power rank {len(reduced)}")


def pieri():
    checked = 0
    for i in range(5,65):
        for v in range(3,i):
            for H in range(v-2):
                for s in range(v-H,v+1):
                    row = i+v-s
                    assert row <= i+H and row >= i >= s >= 2
                    assert (row-i)+(s-2) == v-2
                    checked += 1
    print("Pieri containments for (11)",checked)


if __name__ == "__main__":
    basic(2,18)
    basic(3,12)
    incoming(None,(8,9),8,8)
    incoming(None,(8,8,9),8,10)
    incoming(None,(9,10),9,12)
    incoming(None,(8,9),8,9,1)
    pieri()
