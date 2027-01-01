"""Gelfand--Tsetlin certificate at d=6. Run from even-critical."""
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "critical-factor"))
import chains as gt


def next_rows(row):
    """Untwisted interlacings obtained by adding a horizontal four-strip."""
    slots = len(row)+1
    pad = row+(0,)
    bounds = (4,) + tuple(min(4, a-b) for a,b in zip(row, pad[1:]))
    def extend(i, remaining, prefix):
        if i == slots:
            if remaining == 0:
                yield prefix
            return
        if i >= 5:
            assert pad[i] == 0
        for k in range(1+min(remaining, bounds[i] if i<5 else 0)):
            yield from extend(i+1, remaining-k, prefix+(pad[i]+k,))
    yield from extend(0, 4, ())


def test(prime, method):
    assert all(prime%k for k in range(2,isqrt(prime)+1))
    gt.P = prime
    gt.simple.cache_clear()
    print("prime", prime, "method", method)
    prefix = ((6,), (6,6), (6,6,6))
    surviving = {}
    for p in (1,3):
        a = (6+p,6,6,4-p)
        surviving[a] = [{prefix+(a,):1}]
    for count in range(2,7):
        candidates = {}
        k = 2+count
        for row,vectors in surviving.items():
            for top in next_rows(row):
                assert sum(top) == 18+4*count
                assert all(a>=b>=c for a,b,c in zip(top,row,top[1:]))
                for vec in vectors:
                    candidates.setdefault(top,[]).append(
                        {ch+(top,):x for ch,x in vec.items()})

        def relation(vec):
            if method == "swap":
                return gt.add(gt.swap(k,4,vec),vec)
            for p in (1,3):
                vec = gt.add(gt.root(k+1,k,gt.root(k,k+1,vec)),vec,-p*(p+1))
            return vec

        surviving = {}
        for top,basis in candidates.items():
            out = gt.impose(basis,relation)
            if out:
                surviving[top] = out
        print(count, "donors", len(candidates), "candidate types",
              sum(map(len,candidates.values())), "columns",
              len(surviving), "surviving types",
              sum(map(len,surviving.values())), "surviving columns")
    assert not surviving


if __name__ == "__main__":
    assert __debug__
    test(1000003, "swap")
    test(1000033, "strings")
